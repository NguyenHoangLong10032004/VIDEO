"""Gom các file ket-qua/t*.md thành ket-qua/BAO-CAO-MAY.md (phần số đo do máy ghi)."""
import glob, os, time
import chung as C

parts = ['# Báo cáo máy · bộ test Mac render AI cho CEO', '', 'Lúc: %s' % time.strftime('%Y-%m-%d %H:%M'), '']
for p in sorted(glob.glob(os.path.join(C.KQ, 't*.md'))):
    parts.append(open(p, encoding='utf-8').read().strip())
    parts.append('')
out = os.path.join(C.KQ, 'BAO-CAO-MAY.md')
open(out, 'w', encoding='utf-8').write('\n'.join(parts) + '\n')
print(out)
