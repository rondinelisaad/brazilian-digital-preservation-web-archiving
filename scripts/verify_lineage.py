from pathlib import Path
import csv, hashlib, json
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
H = ROOT / 'data/private/history'
A = ROOT / 'audit/private'
csv.field_size_limit(100_000_000)
def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        header = f.readline(); f.seek(0)
        sep = ';' if header.count(';') > header.count(',') else ','
        rows = list(csv.DictReader(f, delimiter=sep))
        assert all(None not in row and None not in row.values() for row in rows), path
        return rows
def ids(rows):
    values = [r['id'] for r in rows]
    assert all(values) and len(values)==len(set(values)), 'IDs inválidos'
    return set(values)
versions=read(A/'corpus_versions.csv'); lineage=read(A/'record_lineage.csv'); universe=ids(lineage)
assert len(universe)==2021
prev=None; transitions=[]; events=[]
for v in versions:
    p=H/v['arquivo']; assert hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256'], p
    rows=read(p); ids(rows)
    if v['filtro']: rows=[r for r in rows if r[v['filtro']]=='included']
    current=ids(rows); assert len(current)==int(v['n']) and current<=universe
    strict=ids(read(H/v['estrito_arquivo'])) if v['estrito_arquivo'] else set()
    if v['estrito_arquivo']: assert len(strict)==int(v['n_estrito']) and strict<=current
    col='v'+v['versao']
    for r in lineage:
        i=r['id']; expected='FORA' if i not in current else ('ESTRITO' if i in strict else 'APENAS_AMPLIADO' if v['estrito_arquivo'] else 'INCLUIDO')
        assert r[col]==expected,(col,i,r[col],expected)
    if prev is not None:
        removed=prev-current; added=current-prev
        transitions.append(dict(de=last,para=v['versao'],removidos=str(len(removed)),adicionados=str(len(added)),saldo=str(len(added)-len(removed))))
        events.extend((last,v['versao'],i,'REMOVIDO') for i in removed)
        events.extend((last,v['versao'],i,'ADICIONADO') for i in added)
    prev=current; last=v['versao']; print('PASS snapshot',last)
assert transitions==read(A/'corpus_transitions.csv')
assert Counter(events)==Counter(tuple(r[k] for k in ('de','para','id','evento')) for r in read(A/'membership_events.csv'))
for r in read(A/'decision_registry.csv'):
    source=read(H/r['arquivo']); assert json.loads(r['original'])==source[int(r['registro'])-1], (r['arquivo'],r['registro'])
assert len(current)==696 and len(strict)==617
print('PASS transições, eventos, decisões e cenários finais')
print('LINEAGE_STATUS=PASSED')
