from pathlib import Path
import re
base=Path(r'c:\Users\User\Desktop\Labyrinth2')
text=(base/'index.html').read_text('utf-8')
ids = re.findall(r'id="([^"]+)"', text)
pattern = re.compile(r"getElementById\('([^']+)'\)|getElementById\(\"([^\"]+)\"\)|querySelector\('([^']+)'\)|querySelector\(\"([^\"]+)\"\)")
used=[]
for m in pattern.findall(text):
    used.extend([x for x in m if x])
ids=sorted(set(ids))
used=sorted(set(used))
missing=[i for i in used if i not in ids]
print('html_ids',len(ids))
print('used_ids',len(used))
print('missing',missing)
print('used_sample',used[:80])
