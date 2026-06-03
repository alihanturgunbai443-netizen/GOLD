from pathlib import Path
import re
base = Path(r'c:\Users\User\Desktop\Labyrinth2')
for name in ['index.html', 'script.js']:
    p = base / name
    text = p.read_text('utf-8')
    if name == 'index.html':
        m = re.search(r'<script>(.*?)</script>', text, re.S)
        text = m.group(1) if m else text
    print('FILE', name)
    print('len', len(text))
    print('braces', text.count('{'), text.count('}'))
    print('parens', text.count('('), text.count(')'))
    print('brackets', text.count('['), text.count(']'))
    print('single', text.count("'"), 'double', text.count('"'), 'backtick', text.count('`'))
    print('-' * 20)
