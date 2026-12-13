"""Document existing decisions without changing the analytical baseline."""
from pathlib import Path
import csv, json, collections, unicodedata, re, argparse
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(); p.add_argument('--results',type=Path,default=ROOT/'results/generated'); args=p.parse_args()
O=ROOT/'audit/private/decisions'; S=O/'sources'
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f,delimiter=';'))
def save(name,rows):
 with (O/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';'); w.writeheader(); w.writerows(rows)
def key(x): return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower()).strip()
u=read(args.results/'universo_rastreavel.csv'); a=read(args.results/'ampliado.csv'); s=read(args.results/'estrito.csv'); ai={r['id']:r for r in a}; si={r['id'] for r in s}; ui={r['id'] for r in u}
assert len(ui)==len(u)==2021 and len(ai)==len(a)==696 and len(si)==len(s)==617 and si<=ai.keys()<=ui
fields=['status_triagem','motivo_exclusao','dedup_status','decisoes_triagem','decisoes_deduplicacao','decisoes_afiliacao','categoria_principal','decisao_classificacao','auditoria_decisao','auditoria_justificativa','auditoria_id_principal','decisao_auditoria_prioritaria','tipo_documental_confirmado','status_consolidado','motivo_consolidacao','decisao_p1','decisao_p2','decisao_p3','ids_duplicatas_global','pendencias_validacao','motivo_rodada']
rows=[]; states=[]
for r in u:
 id=r['id']; state='ESTRITO' if id in si else 'APENAS_AMPLIADO' if id in ai else 'FORA'; assert state==r['cenario_analitico']; states.append(dict(id=id,cenario=state,categoria=ai.get(id,r)['categoria_principal'],status_consolidado=r['status_consolidado'],motivo_consolidacao=r['motivo_consolidacao'],motivo_rodada=r['motivo_rodada']))
 for f in fields:
  if r.get(f,'').strip(): rows.append(dict(id=id,campo=f,valor=r[f],fonte='universo_rastreavel.csv'))
save('record_status.csv',states); save('decision_fields.csv',rows)
auth=[]
for r in a:
 for typ,col in [('autor','autores_analise'),('instituicao','instituicoes_analise'),('periodico','periodico_canonico')]:
  vals=[r[col]] if typ=='periodico' else json.loads(r[col] or '[]')
  for v in sorted(set(vals)):
   if v and (typ=='periodico' or key(v)): auth.append(dict(id=r['id'],tipo=typ,nome=v,chave=v if typ=='periodico' else key(v),cenario=r['cenario'],fonte='ampliado.csv'))
save('applied_authorities.csv',auth)
registry=[]
for f in sorted(S.glob('*.csv')):
 if 'autoridade' not in f.name and 'periodicos' not in f.name: continue
 for i,r in enumerate(read(f),1): registry.append(dict(fonte=f.name,registro=i,decisao=r.get('decisao',''),original=json.dumps(r,ensure_ascii=False,sort_keys=True)))
save('authority_registry.csv',registry)
hist=read(S/'decision_registry.csv'); events=read(S/'membership_events.csv')
summary=dict(universo=len(u),ampliado=len(a),estrito=len(s),pendencias=len(a)-len(s),campos_decisao=len(rows),decisoes_historicas=len(hist),eventos_historicos=len(events),linhas_autoridades_historicas=len(registry),vinculos_autoridades_aplicadas=len(auth),entidades={t:len({r['chave'] for r in auth if r['tipo']==t}) for t in ['autor','instituicao','periodico']},estados=dict(collections.Counter(r['cenario'] for r in states)))
assert summary['entidades']=={'autor':1145,'instituicao':269,'periodico':182}
(O/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(json.dumps(summary,ensure_ascii=False,indent=2)); print('DECISIONS_STATUS=PASSED')
