import os
import sys
import re
import time
import json
import hashlib
from deep_translator import GoogleTranslator

HASH_FILE = os.path.join('docs', '.translation_hashes.json')

def load_hashes():
    if os.path.exists(HASH_FILE):
        try:
            with open(HASH_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_hashes(hashes):
    try:
        with open(HASH_FILE, 'w', encoding='utf-8') as f:
            json.dump(hashes, f, indent=2, sort_keys=True)
    except Exception as e:
        print(f"⚠️ Could not save hash cache: {e}")

def compute_file_hash(filepath):
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def batch_translate_texts(translator, texts, max_batch_chars=3000):
    """
    Translates a list of strings efficiently in batches using [[[i]]] markers.
    Deduplicates identical strings and returns a list matching original length and order.
    """
    if not texts:
        return []

    unique_texts = []
    seen = {}
    text_to_unique_idx = []
    for t in texts:
        stripped = t.strip() if t else ""
        if not stripped:
            text_to_unique_idx.append(None)
            continue
        if stripped not in seen:
            seen[stripped] = len(unique_texts)
            unique_texts.append(stripped)
        text_to_unique_idx.append(seen[stripped])

    translated_unique = {}
    current_batch = []
    current_len = 0

    def process_batch(batch):
        if not batch:
            return
        payload_parts = [f"[[[{idx}]]]\n{txt}" for idx, txt in batch]
        payload = "\n".join(payload_parts)
        translated_payload = translate_with_retry(translator, payload)
        
        pattern = re.compile(r'\[\s*\[\s*\[\s*(\d+)\s*\]\s*\]\s*\]\s*([\s\S]*?)(?=(?:\[\s*\[\s*\[|\Z))')
        for m in pattern.finditer(translated_payload):
            try:
                idx = int(m.group(1))
                val = m.group(2).strip()
                translated_unique[idx] = val
            except (ValueError, IndexError):
                pass
        # Fallback for any missing items in batch
        for idx, txt in batch:
            if idx not in translated_unique:
                translated_unique[idx] = txt

    for idx, txt in enumerate(unique_texts):
        item_len = len(txt) + 20
        if current_len + item_len > max_batch_chars and current_batch:
            process_batch(current_batch)
            current_batch = []
            current_len = 0
        current_batch.append((idx, txt))
        current_len += item_len

    if current_batch:
        process_batch(current_batch)

    # Reconstruct results matching original texts
    results = []
    for orig, u_idx in zip(texts, text_to_unique_idx):
        if u_idx is None:
            results.append(orig)
        else:
            trans = translated_unique.get(u_idx, orig)
            results.append(trans)

    return results

def translate_markdown():
    source_dir = os.path.join('docs/user')
    
    if not os.path.exists(source_dir):
        print(f"❌ ERROR: Cannot find the '{source_dir}' folder.")
        return

    force_all = os.environ.get('FORCE_TRANSLATE') in ('1', 'true', 'True') or '--force' in sys.argv
    if force_all:
        print("⚡ Force mode enabled: retranslating all documents.")

    target_languages = {
        'fr': 'French',
        'es': 'Spanish',
        'pt': 'Portuguese'
    }

    hashes = load_hashes()
    files_to_process = sorted([f for f in os.listdir(source_dir) if f.endswith('.md')])

    # Determine which files need translation
    pending_files = []
    source_hashes = {}
    for filename in files_to_process:
        source_file = os.path.join(source_dir, filename)
        src_hash = compute_file_hash(source_file)
        source_hashes[filename] = src_hash

        targets_exist = all(
            os.path.exists(os.path.join('i18n', lc, 'docusaurus-plugin-content-docs', 'current', 'user', filename))
            for lc in target_languages
        )
        if force_all or not targets_exist or hashes.get(filename) != src_hash:
            pending_files.append(filename)
        else:
            print(f"⏭️ Skipping {filename} (Up-to-date, hash: {src_hash[:8]})")

    if not pending_files:
        print("\n✨ All documentation translations are up-to-date! Nothing to do.")
        return

    print(f"\n📋 Documents to translate ({len(pending_files)}/{len(files_to_process)}): {', '.join(pending_files)}")

    failed_files = set()

    for lang_code, lang_name in target_languages.items():
        print(f"\n{'='*50}")
        print(f"🌍 STARTING TRANSLATIONS FOR: {lang_name.upper()} ({lang_code})")
        print(f"{'='*50}")
        
        target_dir = os.path.join('i18n', lang_code, 'docusaurus-plugin-content-docs', 'current', 'user')
        os.makedirs(target_dir, exist_ok=True)
        
        translator = GoogleTranslator(source='en', target=lang_code)
        
        for filename in pending_files:
            global _current_file_failed
            _current_file_failed = False
            target_file = os.path.join(target_dir, filename)
            print(f"\n📄 Processing: {filename} -> {lang_code}...")
            with open(os.path.join(source_dir, filename), 'r', encoding='utf-8') as f:
                content = f.read()
                
            # 1. Protect Frontmatter
            fm_match = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
            if fm_match:
                frontmatter = f"---\n{fm_match.group(1)}\n---\n"
                body = content[fm_match.end():]
            else:
                frontmatter = ""
                body = content

            # 2. Protect Full <style>...</style> blocks (Protects all CSS code)
            style_blocks = list(set(re.findall(r'<style[^>]*>[\s\S]*?</style>', body, re.IGNORECASE)))
            for i, block in enumerate(style_blocks):
                body = body.replace(block, f'[{{ZXCSTYLE{i}ZXC}}]')

            # 2a. Protect SVGs (Protects all vector XML code from translation)
            svg_blocks = list(set(re.findall(r'<svg\b[^>]*>[\s\S]*?</svg>', body, re.IGNORECASE)))
            for i, block in enumerate(svg_blocks):
                body = body.replace(block, f'[{{ZXCSVG{i}ZXC}}]')

            # 2b. Translate & Protect HTML Tables (Document-wide fast batch translation)
            html_table_blocks = []
            for match in re.finditer(r'^\s*<table\b[^>]*>[\s\S]*?</table>\s*$', body, re.MULTILINE | re.IGNORECASE):
                html_table_blocks.append(match.group())
            html_table_blocks = sorted(set(html_table_blocks), key=len, reverse=True)
            
            all_cells = []
            for tbl_idx, tbl in enumerate(html_table_blocks):
                cell_pattern = re.compile(r'(<t[dh]\b[^>]*>)([\s\S]*?)(</t[dh]>)', re.IGNORECASE)
                for m in cell_pattern.finditer(tbl):
                    cell_content = m.group(2)
                    itags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', cell_content)))
                    temp = cell_content
                    for idx, it in enumerate(itags):
                        temp = temp.replace(it, f'[{{ZXCTBLTAG{idx}ZXC}}]')
                    all_cells.append({
                        'tbl_idx': tbl_idx,
                        'match': m,
                        'protected_text': temp,
                        'itags': itags
                    })

            if all_cells:
                all_cell_texts = [c['protected_text'] for c in all_cells]
                translated_all_cells = batch_translate_texts(translator, all_cell_texts)
                for cell_info, trans in zip(all_cells, translated_all_cells):
                    for idx, it in enumerate(cell_info['itags']):
                        fixed = re.sub(r'</?br\b[^>]*>', '<br />', it, flags=re.IGNORECASE)
                        pat = re.compile(rf'\[{{\s*Z\s*X\s*C\s*T\s*B\s*L\s*T\s*A\s*G\s*{idx}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                        trans = pat.sub(lambda m, t=fixed: t, trans)
                    cell_info['translated_text'] = trans

            translated_tables = []
            for tbl_idx, tbl in enumerate(html_table_blocks):
                tbl_cells = [c for c in all_cells if c['tbl_idx'] == tbl_idx]
                t_trans = tbl
                for cell_info in reversed(tbl_cells):
                    start, end = cell_info['match'].span()
                    repl = f"{cell_info['match'].group(1)}{cell_info['translated_text']}{cell_info['match'].group(3)}"
                    t_trans = t_trans[:start] + repl + t_trans[end:]
                translated_tables.append(t_trans)
                body = body.replace(tbl, f'[{{ZXCTBL{tbl_idx}ZXC}}]')

            # 2c. Translate & Protect HTML Lists (Document-wide fast batch translation)
            html_list_blocks = []
            for tag_name in ['ol', 'ul']:
                pattern = re.compile(
                    rf'^\s*<{tag_name}\b[^>]*>[\s\S]*?</{tag_name}>\s*$',
                    re.MULTILINE | re.IGNORECASE
                )
                for match in pattern.finditer(body):
                    html_list_blocks.append(match.group())
            html_list_blocks = sorted(set(html_list_blocks), key=len, reverse=True)

            all_lis = []
            for list_idx, lst in enumerate(html_list_blocks):
                li_pattern = re.compile(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', re.IGNORECASE)
                for m in li_pattern.finditer(lst):
                    li_content = m.group(2)
                    itags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', li_content)))
                    temp = li_content
                    for idx, it in enumerate(itags):
                        temp = temp.replace(it, f'[{{ZXCLISTAG{idx}ZXC}}]')
                    all_lis.append({
                        'list_idx': list_idx,
                        'match': m,
                        'protected_text': temp,
                        'itags': itags
                    })

            if all_lis:
                all_li_texts = [li['protected_text'] for li in all_lis]
                translated_all_lis = batch_translate_texts(translator, all_li_texts)
                for li_info, trans in zip(all_lis, translated_all_lis):
                    for idx, it in enumerate(li_info['itags']):
                        fixed = re.sub(r'</?br\b[^>]*>', '<br />', it, flags=re.IGNORECASE)
                        pat = re.compile(rf'\[{{\s*Z\s*X\s*C\s*L\s*I\s*S\s*T\s*A\s*G\s*{idx}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                        trans = pat.sub(lambda m, t=fixed: t, trans)
                    li_info['translated_text'] = trans

            translated_lists = []
            for list_idx, lst in enumerate(html_list_blocks):
                lst_lis = [li for li in all_lis if li['list_idx'] == list_idx]
                l_trans = lst
                for li_info in reversed(lst_lis):
                    start, end = li_info['match'].span()
                    repl = f"{li_info['match'].group(1)}{li_info['translated_text']}{li_info['match'].group(3)}"
                    l_trans = l_trans[:start] + repl + l_trans[end:]
                translated_lists.append(l_trans)
                body = body.replace(lst, f'[{{ZXCLIST{list_idx}ZXC}}]')

            # 3. Protect Markdown Code Blocks (```code```)
            code_blocks = list(set(re.findall(r'```[\s\S]*?```', body)))
            for i, cb in enumerate(code_blocks):
                body = body.replace(cb, f'[{{ZXCCODE{i}ZXC}}]')

            # 4. Protect Inline Code Snippets (`code`)
            inline_code = list(set(re.findall(r'`[^`]+`', body)))
            for i, ic in enumerate(inline_code):
                body = body.replace(ic, f'[{{ZXCINLINE{i}ZXC}}]')

            # 5. Protect Image links (![alt](url))
            images = list(set(re.findall(r'!\[.*?\]\(.*?\)', body)))
            for i, img in enumerate(images):
                body = body.replace(img, f'[{{ZXCIMG{i}ZXC}}]')

            # 6. Protect robust HTML tags (Safely captures style="..." without breaking)
            html_tags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', body)))
            for i, tag in enumerate(html_tags):
                body = body.replace(tag, f'[{{ZXCHTML{i}ZXC}}]')

            # 7. Protect stray Comparison Operators and Entities (<, >, &lt;, &gt;)
            comparisons = list(set(re.findall(r'&[lg]t;|[<>]', body)))
            for i, comp in enumerate(comparisons):
                body = body.replace(comp, f'[{{ZXCCOMP{i}ZXC}}]')

            # 8. Protect Markdown Table separator lines
            table_separators = []
            for line in body.split('\n'):
                stripped = line.strip()
                if not stripped: continue
                if re.fullmatch(r'[\|\-\:\s]+', stripped) and '-' in stripped and '|' in stripped:
                    table_separators.append(line)
            table_separators = list(set(table_separators))
            for i, sep in enumerate(table_separators):
                body = body.replace(sep, f'[{{ZXCSEP{i}ZXC}}]')
                
            # Split by paragraphs and translate
            paragraphs = body.split('\n\n')
            translated_paragraphs = []
            current_batch = []
            current_length = 0
            
            for p in paragraphs:
                if len(p) > 4000:
                    if current_batch:
                        batch_text = '\n\n'.join(current_batch)
                        translated_paragraphs.append(translate_with_retry(translator, batch_text))
                        current_batch = []
                        current_length = 0
                    
                    lines = p.split('\n')
                    translated_lines = []
                    current_line_batch = []
                    current_line_length = 0
                    
                    for line in lines:
                        if len(line) > 4000:
                            if current_line_batch:
                                translated_lines.append(translate_with_retry(translator, '\n'.join(current_line_batch)))
                                current_line_batch = []
                                current_line_length = 0
                            
                            sub_chunks = [line[i:i+4000] for i in range(0, len(line), 4000)]
                            translated_sub_chunks = [translate_with_retry(translator, sc) for sc in sub_chunks]
                            translated_lines.append("".join([sc for sc in translated_sub_chunks if sc]))
                        else:
                            if current_line_length + len(line) < 4000:
                                current_line_batch.append(line)
                                current_line_length += len(line) + 1
                            else:
                                translated_lines.append(translate_with_retry(translator, '\n'.join(current_line_batch)))
                                current_line_batch = [line]
                                current_line_length = len(line) + 1
                                
                    if current_line_batch:
                        translated_lines.append(translate_with_retry(translator, '\n'.join(current_line_batch)))
                        
                    translated_paragraphs.append('\n'.join([tl for tl in translated_lines if tl]))
                else:
                    if current_length + len(p) < 4000:
                        current_batch.append(p)
                        current_length += len(p) + 2
                    else:
                        batch_text = '\n\n'.join(current_batch)
                        translated_paragraphs.append(translate_with_retry(translator, batch_text))
                        current_batch = [p]
                        current_length = len(p) + 2
                        
            if current_batch:
                batch_text = '\n\n'.join(current_batch)
                translated_paragraphs.append(translate_with_retry(translator, batch_text))

            safe_paragraphs = [str(p) if p is not None else "" for p in translated_paragraphs]
            translated_body = '\n\n'.join(safe_paragraphs)
            
            # --- STRIP HALLUCINATED HTML TAGS ---
            translated_body = re.sub(r'</?(?:b|strong)\b[^>]*>', '**', translated_body, flags=re.IGNORECASE)
            translated_body = re.sub(r'</?(?:i|em)\b[^>]*>', '*', translated_body, flags=re.IGNORECASE)
            translated_body = re.sub(r'[<>]', '', translated_body)
            translated_body = re.sub(r'\*\*\*\*', '**', translated_body)
            
            # --- RESTORATION PHASE ---
            # Restore HTML Tags (individual tags)
            for i, tag in enumerate(html_tags):
                fixed_tag = re.sub(r'</?br\b[^>]*>', '<br />', tag, flags=re.IGNORECASE)
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*H\s*T\s*M\s*L\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=fixed_tag: t, translated_body)

            # Restore Image links
            for i, img in enumerate(images):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*I\s*M\s*G\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=img: t, translated_body)

            # Restore Inline Code
            for i, ic in enumerate(inline_code):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*I\s*N\s*L\s*I\s*N\s*E\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=ic: t, translated_body)
                
            # Restore Code Blocks
            for i, cb in enumerate(code_blocks):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*C\s*O\s*D\s*E\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=cb: t, translated_body)

            # Restore Style Blocks
            for i, block in enumerate(style_blocks):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*S\s*T\s*Y\s*L\s*E\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=block: t, translated_body)

            # Restore SVGs
            for i, svg in enumerate(svg_blocks):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*S\s*V\s*G\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=svg: t, translated_body)

            # Restore Translated Tables
            for i, tbl in enumerate(translated_tables):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*T\s*B\s*L\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=tbl: t, translated_body)

            # Restore Translated Lists
            for i, lst in enumerate(translated_lists):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*L\s*I\s*S\s*T\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=lst: t, translated_body)

            # Restore Comparisons as safe entities for MDX compatibility
            for i, comp in enumerate(comparisons):
                safe_comp = comp
                if comp == '<': safe_comp = '&lt;'
                elif comp == '>': safe_comp = '&gt;'
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*C\s*O\s*M\s*P\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=safe_comp: t, translated_body)
                
            # Restore Table Separators
            for i, sep in enumerate(table_separators):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*S\s*E\s*P\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=sep: t, translated_body)

            # --- POST-PROCESSING FIXES FOR MDX ---
            translated_body = re.sub(r'</li>\s*</li>\s*</ol>', '</li></ol></li>', translated_body)
            translated_body = re.sub(r'</ol>\s*</li>\s*</li>', '</li></ol></li>', translated_body)
            translated_body = re.sub(r'\n\n([^<]*</li>)', r' \1', translated_body)
            translated_body = translated_body.replace('<u> doivent être téléchargés, <u>', '<u> doivent être téléchargés, </u>')
            translated_body = translated_body.replace('<u> doivent être téléchargés', 'doivent être téléchargés')
            
            # Fix unbalanced tags globally to prevent MDX compilation errors
            all_tags = set(re.findall(r'</?([a-zA-Z0-9]+)\b', translated_body, flags=re.IGNORECASE))
            self_closing_tags = {'br', 'hr', 'img', 'input', 'meta', 'link'}
            
            for tag in all_tags:
                if tag.lower() in self_closing_tags:
                    continue
                open_matches = len(re.findall(rf'<{tag}\b[^>]*(?<!/)>', translated_body, flags=re.IGNORECASE))
                close_matches = len(re.findall(rf'</{tag}\b[^>]*>', translated_body, flags=re.IGNORECASE))
                if open_matches != close_matches:
                    translated_body = re.sub(rf'</?{tag}\b[^>]*>', '', translated_body, flags=re.IGNORECASE)
            
            # Save the file
            with open(target_file, 'w', encoding='utf-8') as f:
                f.write(frontmatter + translated_body)

            if _current_file_failed:
                failed_files.add(filename)
                print(f"⚠️ Saved with fallback English chunks (will retry next run): {target_file}")
            else:
                print(f"✅ Saved: {target_file}")

    # Update hash cache only for files that translated completely without chunk failures
    for filename in pending_files:
        if filename not in failed_files:
            hashes[filename] = source_hashes[filename]
    save_hashes(hashes)
    print("\n🎉 Translation pass completed and cache updated successfully!")

_current_file_failed = False

def translate_with_retry(translator, text, retries=5):
    global _current_file_failed
    if not text or not text.strip():
        return text if text is not None else ""
        
    if re.fullmatch(r'(\s*\[\{ZXC[A-Z]+[0-9]+ZXC\}\]\s*)+', text.strip()):
        return text
        
    for attempt in range(retries):
        try:
            result = translator.translate(text)
            if result is None:
                raise ValueError("Google API returned None")
            # 2.0s sleep between calls ensures we stay safely below Google's 5 req/sec free limit
            time.sleep(2.0) 
            return result
        except Exception as e:
            err_msg = str(e)
            is_rate_limit = "TooManyRequests" in err_msg or "too many requests" in err_msg.lower() or "429" in err_msg
            
            # On rate-limiting (429), Google requires a 20-30s cooling window.
            # Exponential 2s/4s backoff was too fast and kept extending the penalty.
            wait_time = (20 + attempt * 15) if is_rate_limit else (2 ** (attempt + 1))
            
            print(f"   ⚠️ API Error (Attempt {attempt+1}/{retries}). Rate limited: {is_rate_limit}. Waiting {wait_time}s to retry... ({e})")
            time.sleep(wait_time)
            
    print("   ❌ Translation failed for this chunk. Keeping original text.")
    _current_file_failed = True
    return text

if __name__ == "__main__":
    translate_markdown()
