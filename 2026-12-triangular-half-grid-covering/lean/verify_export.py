"""复核导出内容的名称、公理集和完整性。证明项另由三个重放命令检查。"""
from hashlib import sha256
from pathlib import Path
import json

p = Path(__file__).with_name('nine.ndjson')
targets = {'lowerForLines', 'upperForLines', 'exactOne', 'exactFive', 'exactSix',
           'exactSeven', 'equalityCriterion', 'halfGridLower', 'halfGridTight'}
names = {0: ''}
proofs, axioms = set(), set()
digest = sha256()
with p.open('rb') as lines:
    for line in lines:
        digest.update(line)
        row = json.loads(line)
        if 'in' in row:
            if 'str' in row:
                node, label = row['str'], row['str']['str']
            else:
                node, label = row['num'], str(row['num']['i'])
            prefix = names[node['pre']]
            names[row['in']] = (prefix + '.' if prefix else '') + label
        for kind, dest in [('thm', proofs), ('axiom', axioms)]:
            if kind in row:
                dest.add(names[row[kind]['name']])
found = {name for name in targets if 'TriangleGrid.'+name in proofs}
print('公理', sorted(axioms))
print('目标', sorted(found))
print('导出文件', p.stat().st_size, digest.hexdigest())
if found != targets or axioms != {'propext','Classical.choice','Quot.sound'}:
    raise ValueError('目标或公理集与记录不符')
if digest.hexdigest() != '454375146d6e9d27702e73eb80b7b45b8999cc2080b0089037e668cca11a5863':
    raise ValueError('导出文件与记录不符')
