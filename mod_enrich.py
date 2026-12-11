import re
with open('enrich_0920.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Change the bulletin date reference from 2026-12-06 to 2026-12-13
old_header = '# 2026-12-06 주보 데이터 보강 스크립트'
new_header = '# 2026-12-13 주보 데이터 보강 스크립t'
if old_header in content:
    content = content.replace(old_header, new_header, 1)
    print("Updated header")

# Find and print lines with 12-06 references
for i, line in enumerate(content.split('\n')):
    if '12-06' in line:
        print(f'Line {i+1}: {line}')

# Also check for the output file path in the log
if '2026-12-06.json' in content:
    print("Found 2026-12-06.json in content")
    # Replace the output path - the script writes to this file
    # The save line is in the log, not code, but let me check
    content = content.replace('2026-12-06.json', '2026-12-13.json')
    print("Replaced 2026-12-06.json with 2026-12-13.json")

with open('enrich_0920.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("Done")
