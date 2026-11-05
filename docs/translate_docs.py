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

    for lang_code, lang_name in target_languages.items():
        print(f"\n{'='*50}")
        print(f"🌍 STARTING TRANSLATIONS FOR: {lang_name.upper()} ({lang_code})")
        print(f"{'='*50}")
        
        target_dir = os.path.join('i18n', lang_code, 'docusaurus-plugin-content-docs', 'current', 'user')
        os.makedirs(target_dir, exist_ok=True)
        
        translator = GoogleTranslator(source='en', target=lang_code)
        
        for filename in pending_files:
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

            # 2b. Translate & Protect HTML Tables (Translates cells in fast batches while preserving table structure & JSX styles)
            html_table_blocks = []
            for match in re.finditer(r'^\s*<table\b[^>]*>[\s\S]*?</table>\s*$', body, re.MULTILINE | re.IGNORECASE):
                html_table_blocks.append(match.group())
            html_table_blocks = sorted(set(html_table_blocks), key=len, reverse=True)
            translated_tables = []
            for i, tbl in enumerate(html_table_blocks):
                cell_pattern = re.compile(r'(<t[dh]\b[^>]*>)([\s\S]*?)(</t[dh]>)', re.IGNORECASE)
                cell_matches = list(cell_pattern.finditer(tbl))
                
                # Protect inner HTML tags in each cell
                protected_cell_texts = []
                cell_itags_list = []
                for m in cell_matches:
                    cell_content = m.group(2)
                    itags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', cell_content)))
                    cell_itags_list.append(itags)
                    temp = cell_content
                    for idx, it in enumerate(itags):
                        temp = temp.replace(it, f'[{{ZXCTBLTAG{idx}ZXC}}]')
                    protected_cell_texts.append(temp)
                
                # Batch translate all cells in this table
                translated_cell_texts = batch_translate_texts(translator, protected_cell_texts)
                
                # Restore inner HTML tags
                restored_cell_texts = []
                for trans, itags in zip(translated_cell_texts, cell_itags_list):
                    for idx, it in enumerate(itags):
                        fixed = re.sub(r'</?br\b[^>]*>', '<br />', it, flags=re.IGNORECASE)
                        pat = re.compile(rf'\[{{\s*Z\s*X\s*C\s*T\s*B\s*L\s*T\s*A\s*G\s*{idx}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                        trans = pat.sub(lambda m, t=fixed: t, trans)
                    restored_cell_texts.append(trans)
                
                # Reconstruct table from end to start to preserve character offsets
                t_translated = tbl
                for m, trans in reversed(list(zip(cell_matches, restored_cell_texts))):
                    start, end = m.span()
                    replacement = f"{m.group(1)}{trans}{m.group(3)}"
                    t_translated = t_translated[:start] + replacement + t_translated[end:]
                
                translated_tables.append(t_translated)
                body = body.replace(tbl, f'[{{ZXCTBL{i}ZXC}}]')

            # 2c. Translate & Protect HTML Lists (<ol> and <ul>)
            html_list_blocks = []
            for tag_name in ['ol', 'ul']:
                pattern = re.compile(
                    rf'^\s*<{tag_name}\b[^>]*>[\s\S]*?</{tag_name}>\s*$',
                    re.MULTILINE | re.IGNORECASE
                )
                for match in pattern.finditer(body):
                    html_list_blocks.append(match.group())
            html_list_blocks = sorted(set(html_list_blocks), key=len, reverse=True)
            translated_lists = []
            for i, lst in enumerate(html_list_blocks):
                li_pattern = re.compile(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', re.IGNORECASE)
                li_matches = list(li_pattern.finditer(lst))
                
                # Protect inner HTML tags in each <li>
                protected_li_texts = []
                li_itags_list = []
                for m in li_matches:
                    li_content = m.group(2)
                    itags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', li_content)))
                    li_itags_list.append(itags)
                    temp = li_content
                    for idx, it in enumerate(itags):
                        temp = temp.replace(it, f'[{{ZXCLISTAG{idx}ZXC}}]')
                    protected_li_texts.append(temp)
                
                # Batch translate all <li> in this list
                translated_li_texts = batch_translate_texts(translator, protected_li_texts)
                
                # Restore inner HTML tags
                restored_li_texts = []
                for trans, itags in zip(translated_li_texts, li_itags_list):
                    for idx, it in enumerate(itags):
                        fixed = re.sub(r'</?br\b[^>]*>', '<br />', it, flags=re.IGNORECASE)
                        pat = re.compile(rf'\[{{\s*Z\s*X\s*C\s*L\s*I\s*S\s*T\s*A\s*G\s*{idx}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                        trans = pat.sub(lambda m, t=fixed: t, trans)
                    restored_li_texts.append(trans)
                
                # Reconstruct list from end to start
                l_translated = lst
                for m, trans in reversed(list(zip(li_matches, restored_li_texts))):
                    start, end = m.span()
                    replacement = f"{m.group(1)}{trans}{m.group(3)}"
                    l_translated = l_translated[:start] + replacement + l_translated[end:]
                
                translated_lists.append(l_translated)
                body = body.replace(lst, f'[{{ZXCLIST{i}ZXC}}]')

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
                
            print(f"✅ Saved: {target_file}")

    # Update hash cache for all translated files
    for filename in pending_files:
        hashes[filename] = source_hashes[filename]
    save_hashes(hashes)
    print("\n🎉 Translation pass completed and cache updated successfully!")

def translate_with_retry(translator, text, retries=3):
    if not text or not text.strip():
        return text if text is not None else ""
        
    if re.fullmatch(r'(\s*\[\{ZXC[A-Z]+[0-9]+ZXC\}\]\s*)+', text.strip()):
        return text
        
    for attempt in range(retries):
        try:
            result = translator.translate(text)
            if result is None:
                raise ValueError("Google API returned None")
            time.sleep(1.0) 
            return result
        except Exception as e:
            print(f"   ⚠️ API Error (Attempt {attempt+1}/{retries}). Waiting to retry... ({e})")
            time.sleep(2 ** (attempt + 1)) 
            
    print("   ❌ Translation failed for this chunk. Keeping original text.")
    return text

if __name__ == "__main__":
    translate_markdown()
