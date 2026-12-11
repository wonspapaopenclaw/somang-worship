import json
d = json.load(open('data/bulletins/2026-12-06.json', encoding='utf-8'))
print('bulletinNumber:', d.get('bulletinNumber'))
s = d['services'][0]
print('hymn numbers:', [str(item.get('hymn',{}).get('number','?')) for item in s.get('order',[]) if item.get('hymn')])
reading = s['order'][7].get('reading','MISSING') if len(s.get('order',[]))>7 else 'N/A'
print('reading:', reading[:100])
bible_order = [item for item in s.get('order',[]) if item.get('label')=='성경봉독']
if bible_order:
    verses = bible_order[0].get('verses','MISSING')
    print('bible verses count:', len(verses) if isinstance(verses, list) else 'not list')
    if isinstance(verses, list) and verses:
        print('first verse:', verses[0].get('content','?')[:100])
