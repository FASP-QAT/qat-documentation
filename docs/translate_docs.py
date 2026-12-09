import os
import sys
import re
import time
import json
import hashlib
import urllib.request
import urllib.parse
import urllib.error
from deep_translator import GoogleTranslator

HASH_FILE = os.path.join('docs', '.translation_hashes.json')
_argos_index_updated = False
_argos_installed_langs = set()
_google_rate_limited_globally = False

class HybridTranslator:
    """
    Fast translator using Google GTX JSON endpoint with automatic circuit-breaker
    fallback to offline argostranslate if the runner IP is rate-limited (HTTP 429).
    """
    def __init__(self, source='en', target='fr'):
        self.source = source
        self.target = target
        self.deep_fallback = GoogleTranslator(source=source, target=target)

    def _translate_gtx(self, text):
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={self.source}&tl={self.target}&dt=t"
        data = urllib.parse.urlencode({"q": text}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={
                "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            }
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        if not payload or not isinstance(payload, list) or not payload[0]:
            raise ValueError("Empty response from GTX API")
        return "".join(seg[0] for seg in payload[0] if seg and seg[0])

    def _ensure_argos_model(self):
        global _argos_index_updated
        import argostranslate.package
        if (self.source, self.target) in _argos_installed_langs:
            return
        if not _argos_index_updated:
            print("📦 Updating offline Argos Translate package index...")
            argostranslate.package.update_package_index()
            _argos_index_updated = True
        installed = argostranslate.package.get_installed_packages()
        if any(p.from_code == self.source and p.to_code == self.target for p in installed):
            _argos_installed_langs.add((self.source, self.target))
            return
        available = argostranslate.package.get_available_packages()
        pkg = next((p for p in available if p.from_code == self.source and p.to_code == self.target), None)
        if not pkg:
            raise RuntimeError(f"No offline Argos package found for {self.source}->{self.target}")
        print(f"⬇️ Downloading offline model {self.source}->{self.target}...")
        argostranslate.package.install_from_path(pkg.download())
        _argos_installed_langs.add((self.source, self.target))

    def translate_offline(self, text):
        import argostranslate.translate
        self._ensure_argos_model()
        # Split around placeholders and batch markers so they are never altered by the NMT model
        token_re = re.compile(r'(\[\{\s*ZXC[A-Z0-9]+ZXC\s*\}\]|\[\[\[\d+\]\]\])')
        parts = token_re.split(text)
        out = []
        for part in parts:
            if not part or token_re.fullmatch(part) or not part.strip():
                out.append(part)
            else:
                leading_ws = part[:len(part) - len(part.lstrip())]
                trailing_ws = part[len(part.rstrip()):]
                translated_core = argostranslate.translate.translate(part.strip(), self.source, self.target)
                out.append(f"{leading_ws}{translated_core}{trailing_ws}")
        return "".join(out)

    def translate(self, text):
        global _google_rate_limited_globally
        if _google_rate_limited_globally:
            return self.translate_offline(text)
        return self._translate_gtx(text)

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

def find_balanced_blocks(text, tag_names):
    """Find top-level balanced HTML blocks (supporting arbitrary nesting)."""
    blocks = []
    pos = 0
    open_re = re.compile(r'^\s*<(' + '|'.join(tag_names) + r')\b[^>]*>', re.MULTILINE | re.IGNORECASE)
    while pos < len(text):
        m = open_re.search(text, pos)
        if not m:
            break
        tag = m.group(1).lower()
        start = m.start()
        depth = 1
        scan_pos = m.end()
        tag_re = re.compile(rf'<(/?){tag}\b[^>]*>', re.IGNORECASE)
        for tm in tag_re.finditer(text, scan_pos):
            if tm.group(1) == '/':
                depth -= 1
                if depth == 0:
                    end = tm.end()
                    while end < len(text) and text[end] in ' \t':
                        end += 1
                    blocks.append(text[start:end])
                    pos = end
                    break
            else:
                depth += 1
        else:
            pos = m.end()
    return blocks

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
        
        translator = HybridTranslator(source='en', target=lang_code)
        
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
                    # Convert markdown **bold** inside HTML cells to <strong> so translator cannot break ** delimiters
                    cell_content = re.sub(r'\*\*([^*\n]+?)\*\*', r'<strong>\1</strong>', cell_content)
                    itags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', cell_content)))
                    temp = cell_content
                    for idx, it in enumerate(itags):
                        temp = temp.replace(it, f'[{{ZXCTBLTAG{idx}ZXC}}]')
                    all_cells.append({
                        'tbl_idx': tbl_idx,
                        'match': m,
                        'protected_text': temp,
                        'itags': itags,
                        'leading_ws': cell_content[:len(cell_content) - len(cell_content.lstrip())],
                        'trailing_ws': cell_content[len(cell_content.rstrip()):],
                    })

            if all_cells:
                all_cell_texts = [c['protected_text'] for c in all_cells]
                translated_all_cells = batch_translate_texts(translator, all_cell_texts)
                for cell_info, trans in zip(all_cells, translated_all_cells):
                    # Strip any hallucinated HTML angle brackets before restoring real tags
                    trans = re.sub(r'[<>]', '', trans)
                    # Collapse blank lines inside table cells so MDX does not split JSX paragraphs
                    trans = re.sub(r'\n\s*\n+', '\n', trans)
                    for idx, it in enumerate(cell_info['itags']):
                        fixed = re.sub(r'</?br\b[^>]*>', '<br />', it, flags=re.IGNORECASE)
                        pat = re.compile(rf'\[{{\s*Z\s*X\s*C\s*T\s*B\s*L\s*T\s*A\s*G\s*{idx}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                        trans = pat.sub(lambda m, t=fixed: t, trans)
                    trans = re.sub(r'\n\s*\n+', '\n', trans)
                    cell_info['translated_text'] = f"{cell_info['leading_ws']}{trans}{cell_info['trailing_ws']}"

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

            # 2c. Translate & Protect HTML Lists (Supports arbitrary nesting, document-wide batching)
            html_list_blocks = sorted(set(find_balanced_blocks(body, ['ol', 'ul'])), key=len, reverse=True)

            struct_split_re = re.compile(
                r'(<(?:ol|ul|li)\b(?:[^>"\']|"[^"]*"|\'[^\']*\')*>|</(?:ol|ul|li)\s*>)',
                re.IGNORECASE
            )
            list_parts = []
            all_list_segments = []
            for list_idx, lst in enumerate(html_list_blocks):
                parts = struct_split_re.split(lst)
                list_parts.append(parts)
                for part_idx, part in enumerate(parts):
                    if not part or struct_split_re.fullmatch(part) or not part.strip():
                        continue
                    # Convert markdown **bold** inside HTML lists to <strong> so translator cannot break ** delimiters
                    safe_part = re.sub(r'\*\*([^*\n]+?)\*\*', r'<strong>\1</strong>', part)
                    itags = list(set(re.findall(r'<[a-zA-Z\/](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', safe_part)))
                    temp = safe_part
                    for idx, it in enumerate(itags):
                        temp = temp.replace(it, f'[{{ZXCLISTAG{idx}ZXC}}]')
                    all_list_segments.append({
                        'list_idx': list_idx,
                        'part_idx': part_idx,
                        'protected_text': temp,
                        'itags': itags,
                        'leading_ws': part[:len(part) - len(part.lstrip())],
                        'trailing_ws': part[len(part.rstrip()):],
                    })

            if all_list_segments:
                all_seg_texts = [seg['protected_text'] for seg in all_list_segments]
                translated_segs = batch_translate_texts(translator, all_seg_texts)
                for seg, trans in zip(all_list_segments, translated_segs):
                    # Strip any hallucinated HTML angle brackets before restoring real tags
                    trans = re.sub(r'[<>]', '', trans)
                    # Collapse blank lines inside list items so MDX does not split JSX paragraphs
                    trans = re.sub(r'\n\s*\n+', '\n', trans)
                    for idx, it in enumerate(seg['itags']):
                        fixed = re.sub(r'</?br\b[^>]*>', '<br />', it, flags=re.IGNORECASE)
                        pat = re.compile(rf'\[{{\s*Z\s*X\s*C\s*L\s*I\s*S\s*T\s*A\s*G\s*{idx}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                        trans = pat.sub(lambda m, t=fixed: t, trans)
                    trans = re.sub(r'\n\s*\n+', '\n', trans)
                    list_parts[seg['list_idx']][seg['part_idx']] = f"{seg['leading_ws']}{trans}{seg['trailing_ws']}"

            translated_lists = []
            for list_idx, lst in enumerate(html_list_blocks):
                l_trans = "".join(list_parts[list_idx])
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

            # 4a. Protect Docusaurus heading IDs ({#custom-id}) and MDX comments ({/* ... */})
            mdx_comments = list(set(re.findall(r'\{/\*[\s\S]*?\*/\}', body)))
            for i, mc in enumerate(mdx_comments):
                body = body.replace(mc, f'[{{ZXCMCMT{i}ZXC}}]')

            heading_ids = list(set(re.findall(r'\{#[a-zA-Z0-9_-]+\}', body)))
            for i, hid in enumerate(heading_ids):
                body = body.replace(hid, f'[{{ZXCHID{i}ZXC}}]')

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

            # Restore Docusaurus heading IDs and MDX comments
            for i, hid in enumerate(heading_ids):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*H\s*I\s*D\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=hid: t, translated_body)

            for i, mc in enumerate(mdx_comments):
                pattern = re.compile(rf'\[{{\s*Z\s*X\s*C\s*M\s*C\s*M\s*T\s*{i}\s*Z\s*X\s*C\s*}}\]', re.IGNORECASE)
                translated_body = pattern.sub(lambda m, t=mc: t, translated_body)
                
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
            translated_body = re.sub(r'^(#{1,6})([^\s#])', r'\1 \2', translated_body, flags=re.MULTILINE)
            translated_body = re.sub(r'([^\s])(\{#[a-zA-Z0-9_-]+\})', r'\1 \2', translated_body)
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

def translate_with_retry(translator, text, retries=3):
    global _current_file_failed, _google_rate_limited_globally
    if not text or not text.strip():
        return text if text is not None else ""
        
    if re.fullmatch(r'(\s*\[\{ZXC[A-Z]+[0-9]+ZXC\}\]\s*)+', text.strip()):
        return text

    # Fast path if circuit breaker already tripped to offline mode
    if _google_rate_limited_globally and hasattr(translator, 'translate_offline'):
        try:
            return translator.translate_offline(text)
        except Exception as e:
            print(f"   ❌ Offline translation error: {e}")
            _current_file_failed = True
            return text

    consecutive_429 = 0
    for attempt in range(retries):
        try:
            result = translator.translate(text)
            if result is None:
                raise ValueError("Translator returned None")
            time.sleep(0.5)
            return result
        except Exception as e:
            err_msg = str(e)
            is_rate_limit = (
                (isinstance(e, urllib.error.HTTPError) and e.code == 429)
                or "TooManyRequests" in err_msg
                or "too many requests" in err_msg.lower()
                or "429" in err_msg
            )
            if is_rate_limit:
                consecutive_429 += 1
                if consecutive_429 >= 2 and hasattr(translator, 'translate_offline'):
                    print("   ⚡ Google rate limit detected (429). Switching to offline Argos Translate for the rest of this run...")
                    _google_rate_limited_globally = True
                    try:
                        return translator.translate_offline(text)
                    except Exception as offline_err:
                        print(f"   ❌ Offline fallback failed ({offline_err}). Keeping original text.")
                        _current_file_failed = True
                        return text
                wait_time = 3
            else:
                wait_time = 2 ** (attempt + 1)

            print(f"   ⚠️ API Error (Attempt {attempt+1}/{retries}). Rate limited: {is_rate_limit}. Waiting {wait_time}s... ({e})")
            time.sleep(wait_time)

    # Final attempt with offline fallback if available
    if hasattr(translator, 'translate_offline'):
        try:
            print("   ⚡ Switching chunk to offline Argos Translate...")
            _google_rate_limited_globally = True
            return translator.translate_offline(text)
        except Exception as offline_err:
            print(f"   ❌ Offline fallback failed ({offline_err}).")

    print("   ❌ Translation failed for this chunk. Keeping original text.")
    _current_file_failed = True
    return text

if __name__ == "__main__":
    translate_markdown()
