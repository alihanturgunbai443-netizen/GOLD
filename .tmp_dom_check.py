import re
from pathlib import Path
html = Path(r'c:\Users\User\Desktop\Labyrinth2\index.html').read_text(encoding='utf-8')
js = html
ids = set(re.findall(r'id=["\']([^"\']+)["\']', html))
class_names = set(re.findall(r'class=["\']([^"\']+)["\']', html))
query_ids = set(re.findall(r"getElementById\(['\"]([^'\"]+)['\"]\)", html))
query_classes = set(re.findall(r"querySelector\(['\"]([^'\"]+)['\"]\)", html))
query_s = set(re.findall(r"querySelectorAll\(['\"]([^'\"]+)['\"]\)", html))
print('IDS IN HTML:', len(ids))
print('MISSING IDs:')
for q in sorted(query_ids):
    if q not in ids:
        print(' MISSING getElementById:', q)
print('MISSING querySelector selectors:')
for q in sorted(query_classes.union(query_s)):
    if q.startswith('#') and q[1:] not in ids:
        print(' MISSING querySelector ID:', q)
    elif q.startswith('.'):
        cls = q[1:]
        if not any(cls == c or cls in c.split() for c in class_names):
            print(' MISSING querySelector class:', q)
