import subprocess, json
result = subprocess.run(['git', 'show', 'HEAD:data/bulletins/2026-12-13.json'], capture_output=True, text=True)
d = json.loads(result.stdout)
print('bulletinNumber:', d.get('bulletinNumber'))
print('issueDate:', d.get('issueDate'))
print('services count:', len(d.get('services', [])))
