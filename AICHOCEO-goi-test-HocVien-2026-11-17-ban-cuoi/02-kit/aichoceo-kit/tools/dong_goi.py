"""Dựng kit-text.json: mọi file chữ của kit trong một file (đăng lên artifact kit cùng các file font).
Chạy trong thư mục kit: python3 tools/dong_goi.py"""
import json, os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, K)
from aichoceo import VERSION, DATE

TEXT = ('.py', '.js', '.json', '.md', '.txt')
SKIP_DIRS = {'__pycache__', 'out', 'clips', 'clips_mb60', 'characters_cache'}
files, binary = {}, []
for root, dirs, names in os.walk(K):
    dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith('.'))
    for n in sorted(names):
        p = os.path.join(root, n)
        rel = os.path.relpath(p, K)
        if rel == 'kit-text.json':
            continue
        if rel.startswith('assets/characters/') and not n.endswith('.md'):
            continue
        if n.endswith(TEXT):
            files[rel] = open(p, encoding='utf-8').read()
        elif rel.startswith('assets/fonts/'):
            binary.append(rel)
out = {'kit': 'aichoceo-kit', 'version': VERSION, 'date': DATE, 'binary': sorted(binary), 'files': files}
json.dump(out, open(os.path.join(K, 'kit-text.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('kit %s: %d file chữ, %d file nhị phân, %d KB' % (VERSION, len(files), len(binary), os.path.getsize(os.path.join(K, 'kit-text.json')) // 1024))
