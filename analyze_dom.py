from pathlib import Path
import re
p = Path(r'c:\Users\User\Desktop\Labyrinth2\index.html')
text = p.read_text('utf-8')
ids = set(re.findall(r'id="([^"]+)"', text))
# Any JS within HTML, collect DOM lookups
lookups = set()
for m in re.findall(r"getElementById\('([^']+)'\)|getElementById\(\"([^\"]+)\"\)|querySelector\('([^']+)'\)|querySelector\(\"([^\"]+)\"\)", text):
    lookups.update(x for x in m if x)
print('html_ids', len(ids))
print('lookups', len(lookups))
missing = sorted([x for x in lookups if x not in ids])
print('missing_count', len(missing))
print('missing', missing)
print('sample_ids', sorted(list(ids))[:40])
print('sample_lookups', sorted(list(lookups))[:40])
