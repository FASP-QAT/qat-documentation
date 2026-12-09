#!/usr/bin/env python3
import re
import os
import sys
import glob
import json

# Reuse HybridTranslator and batch_translate_texts from translate_docs.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translate_docs import HybridTranslator, batch_translate_texts

LOCALES = ["es", "fr", "pt"]
TARGET_DIRS = [
    f"i18n/{lang}/docusaurus-plugin-content-docs/current/user"
    for lang in LOCALES
]

def extract_user_sidebar_entries(sidebars_path="sidebars.js"):
    """Extract (item_type, key_or_label, label) entries from userSidebar in sidebars.js."""
    with open(sidebars_path, "r", encoding="utf-8") as f:
        src = f.read()

    start = src.find("userSidebar:")
    end = src.find("developerSidebar:")
    if start == -1 or end == -1:
        return []
    block = src[start:end]

    entries = []
    # Match each object with type: 'category' | 'doc' | 'link' and its label / optional key
    # Since categories contain nested items, scan line-by-line / brace-free regex for type/label/key pairs
    item_re = re.compile(
        r"type:\s*'(category|doc|link)'(?=[,\s}])"
        r"[\s\S]{0,200}?"
        r"label:\s*'((?:[^'\\]|\\.)*)'"
        r"(?:[\s\S]{0,120}?key:\s*'((?:[^'\\]|\\.)*)')?",
        re.MULTILINE,
    )
    # Wait: key may appear before or after label; handle both cleanly per object header
    # Split on "type: '" to inspect each item's own fields before nested "items:" or "}"
    chunks = re.split(r"(?=type:\s*'(?:category|doc|link)')", block)
    for chunk in chunks:
        tm = re.match(r"type:\s*'(category|doc|link)'", chunk)
        if not tm:
            continue
        item_type = tm.group(1)
        # Only inspect up to 'items:' or closing '}' so parent doesn't steal child's key
        header = chunk.split("items:")[0].split("}")[0]
        lm = re.search(r"label:\s*'((?:[^'\\]|\\.)*)'", header)
        if not lm:
            continue
        label = lm.group(1).replace("\\'", "'")
        km = re.search(r"key:\s*'((?:[^'\\]|\\.)*)'", header)
        key_name = km.group(1).replace("\\'", "'") if km else label
        trans_key = f"sidebar.userSidebar.{item_type}.{key_name}"
        entries.append((trans_key, label, item_type))
    return entries

def translate_sidebar_json():
    entries = extract_user_sidebar_entries("sidebars.js")
    if not entries:
        print("⚠️ No userSidebar entries found in sidebars.js")
        return

    labels = [label for _, label, _ in entries]
    print(f"\n📋 Extracted {len(entries)} userSidebar labels from sidebars.js.")

    for lang in LOCALES:
        out_path = os.path.join("i18n", lang, "docusaurus-plugin-content-docs", "current.json")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)

        existing = {}
        if os.path.exists(out_path):
            try:
                with open(out_path, "r", encoding="utf-8") as f:
                    existing = json.load(f)
            except Exception:
                existing = {}

        translator = HybridTranslator(source="en", target=lang)
        translated_labels = batch_translate_texts(translator, labels)

        existing.setdefault("version.label", {
            "message": "Latest",
            "description": "The label for version current",
        })

        for (trans_key, orig_label, item_type), trans_label in zip(entries, translated_labels):
            existing[trans_key] = {
                "message": trans_label,
                "description": f"The label for {item_type} '{orig_label}' in sidebar 'userSidebar'",
            }

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(existing, f, indent=2, ensure_ascii=False)
        print(f"✅ Saved {len(entries)} translated sidebar labels -> {out_path}")

def main():
    total_files_updated = 0
    
    for target_dir in TARGET_DIRS:
        if not os.path.exists(target_dir):
            continue
            
        print(f"\nProcessing {target_dir}...")
        files = sorted(glob.glob(os.path.join(target_dir, '*.md')))
        
        for filepath in files:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Extract the first H1 heading, ignoring any potential HTML or markdown formatting for the title
            h1_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            if not h1_match:
                h1_match = re.search(r'^##\s+(.+)$', content, re.MULTILINE)
                
            if h1_match:
                extracted_title = h1_match.group(1).strip()
                extracted_title = re.sub(r'[*_]+', '', extracted_title)
                extracted_title = re.sub(r'<[^>]+>', '', extracted_title)
                
                original_content = content
                content = re.sub(
                    r'^(title:\s*).*$', 
                    lambda m: f'{m.group(1)}"{extracted_title}"', 
                    content, 
                    flags=re.MULTILINE
                )
                content = re.sub(
                    r'^(sidebar_label:\s*).*$', 
                    lambda m: f'{m.group(1)}"{extracted_title}"', 
                    content, 
                    flags=re.MULTILINE
                )
                
                if content != original_content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"  Updated frontmatter in {os.path.basename(filepath)} -> {extracted_title}")
                    total_files_updated += 1
                    
    print(f"\nTotal files updated with translated frontmatter: {total_files_updated}")
    translate_sidebar_json()

if __name__ == '__main__':
    main()
