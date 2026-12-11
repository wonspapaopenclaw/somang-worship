import json
with open('data/bulletins/2026-12-13.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=== Bulletin Report ===")
print(f"Issue Date: {data['issueDate']}")
print(f"Bulletin Number: {data['bulletinNumber']}")
print()

# Services info
for item in data['services'][0]['order']:
    label = item.get('label', '')
    if label in ['말씀', '성경봉독', '찬송'] and 'hymn' in item:
        hymn = item['hymn']
        print(f"{label}: hymn#{hymn['number']} '{hymn['title']}' image={hymn['image']} verified={hymn['verificationStatus']}")
    elif label:
        print(f"{label}: {item.get('participant', '')}")

print()
# Time variants
for item in data['services'][0]['order']:
    if item.get('label') == '말씀':
        print(f"설교 제목: {item.get('title', '')}")
        print(f"설교자: {item.get('participant', '')}")

print()
# Bible verses
for item in data['services'][0]['order']:
    if '성경' in item.get('label', '') or '봉독' in item.get('label', ''):
        print(f"성경봉독: {item.get('reference', '')}")
        print(f"  verses: {len(item.get('verses', []))}절")
        for v in item.get('verses', []):
            print(f"  - {v['reference']}: {v['content']}")

print()
# Hymn summary
used_hymns = [h['hymn']['number'] for h in data['services'][0]['order'] if h.get('hymn', {}).get('verificationStatus') == 'MISSING']
print(f"Used hymn numbers: {[h['hymn']['number'] for h in data['services'][0]['order'] if h.get('hymn')]}")
print(f"Missing hymn images: {used_hymns if used_hymns else 'None'}")

print()
# OCR extracted text path
import os
extract_path = 'work/tmp/extracted_20261213.txt'
if os.path.exists(extract_path):
    print(f"OCR extracted text: {extract_path}")
else:
    print("OCR extracted text: Not found")

print()
# Git commit
import subprocess
result = subprocess.run(['git', 'log', '--oneline', '-1'], capture_output=True, text=True, cwd='.')
print(f"Latest commit: {result.stdout.strip()}")
