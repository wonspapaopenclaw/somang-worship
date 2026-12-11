import json, sys
if len(sys.argv) < 2:
    print("Usage: python inspect_json.py <json-file-path>", file=sys.stderr)
    sys.exit(1)
fp = sys.argv[1]
d = json.load(open(fp, encoding='utf-8'))
print('keys:', list(d.keys()))
for k, v in d.items():
    if k != 'services':
        print(k, ':', str(v)[:300])
for s in d.get('services', []):
    print('--- service keys:', list(s.keys()))
    print('times:', s.get('times'), '| leader:', s.get('leader'))
    for item in s.get('order', []):
        tv = item.get('timeVariants')
        print(' ', item.get('type'), item.get('label'), '->', json.dumps(tv, ensure_ascii=False)[:200])
