import json
d = json.load(open('data/bulletins/2026-12-13.json', encoding='utf-8'))
s = d['services'][0]
for item in s.get('order', []):
    if item.get('label') == '성경봉독':
        print('성경봉독 item:')
        for k, v in item.items():
            print(f'  {k}: {v}')
        print()
        verses = item.get('verses', 'NOT FOUND')
        if isinstance(verses, list):
            print(f'verses count: {len(verses)}')
            for i, v in enumerate(verses):
                print(f'  verse[{i}]: {v}')
        else:
            print(f'verses: {verses}')
