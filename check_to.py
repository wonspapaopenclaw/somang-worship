import json
d = json.load(open('data/bulletins/2026-12-13.json', encoding='utf-8'))
s = d['services'][0]
print('timeOverrides:', s.get('timeOverrides'))
print()
for i, item in enumerate(s.get('order', [])):
    print(f'order[{i}]: label={item.get("label")}')
    if item.get('hymn'):
        print(f'  hymn: number={item["hymn"].get("number")}, title={item["hymn"].get("title")}, image={item["hymn"].get("image")}')
    if item.get('bible'):
        print(f'  bible: {item["bible"]}')
    if item.get('reading'):
        print(f'  reading: {item["reading"]}')
