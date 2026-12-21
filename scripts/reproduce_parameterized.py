import pandas as pd, numpy as np, json, re, unicodedata, itertools, collections, networkx as nx
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; B=ROOT/'data/private'; O=ROOT/'results/generated'; O.mkdir(parents=True,exist_ok=True); S=B/'consolidacao_global_698'
P=json.loads((ROOT/'config/methodology.json').read_text())
pd.options.mode.copy_on_write=True
def read(f): return pd.read_csv(f,sep=';',dtype=str).fillna('')
def save(d,n): d.to_csv(O/(n+'.csv'),sep=';',index=False,encoding='utf-8-sig')
def arr(x):
 try: return json.loads(x) if x else []
 except: return []
def key(x): return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower()).strip()
a=read(S/'corpus_ampliado_698.csv'); s=read(S/'corpus_estrito_operacional.csv'); g=read(S/'corpus_global_698.csv'); p=read(S/'pendencias_cenario_estrito.csv'); auth=read(B/'corpus_819_autores_instituicoes.csv').set_index('id'); j=read(B/'normalizacao_periodicos_819_proposta.csv'); jm=dict(zip(j.periodico_normalizado,j.periodico_canonico_proposto))
rules=json.loads((B/'record_decisions.json').read_text())
exc=rules['exclusions']
def apply_rules(frame, entries, allowed):
 for rule in entries:
  mask=frame.id.str.endswith(rule['id_suffix'])
  if mask.sum()!=1 or not set(rule['fields']) <= allowed: raise ValueError('Invalid record decision')
  for field,value in rule['fields'].items(): frame.loc[mask,field]=value
log=a[a.id.isin(exc)].copy(); log['decisao_final']=log.id.map(exc); save(log,'exclusoes'); a=a[~a.id.isin(exc)].copy(); s=s[~s.id.isin(exc)].copy(); g=g.copy(); g['cenario_analitico']=np.where(g.id.isin(s.id),'ESTRITO',np.where(g.id.isin(a.id),'APENAS_AMPLIADO','FORA')); g['motivo_rodada']=g.id.map(exc).fillna(''); save(g,'universo_rastreavel');
apply_rules(a,rules['before_authority'],{'periodico_normalizado','data_publicacao'})
from temporal import apply_temporal
a=apply_temporal(a,read(B/'temporal_overrides.csv').set_index('id'),P['year_start'],P['year_end'])
a['ano_indexado']=a.ano; a['periodico_canonico']=a.periodico_normalizado.map(jm).fillna(a.periodico_normalizado); a['cenario']=np.where(a.id.isin(s.id),'ESTRITO','APENAS_AMPLIADO'); a['autoridade_reutilizada']=a.id.isin(auth.index); a['autores_analise']=a.id.map(auth.autores_canonicos).fillna(a.autores); a['instituicoes_analise']=a.id.map(auth.instituicoes_canonicas).fillna(a.instituicoes_brasileiras)
apply_rules(a,rules['after_authority'],{'autores_analise','instituicoes_analise'})
# RC2: article-scoped authority overrides; no global identity merges.
overrides=pd.read_csv(B/'author_review/authority_overrides.csv',dtype=str)
assert overrides.id.is_unique
for rec in overrides.itertuples(index=False):
 mask=a.id==rec.id
 assert mask.sum()==1
 assert set(map(key,arr(a.loc[mask,'autores_analise'].iloc[0])))==set(map(key,arr(rec.before)))
 a.loc[mask,'autores_analise']=rec.after
s=a[a.cenario=='ESTRITO'].copy(); p=a[a.cenario!='ESTRITO'].copy(); save(a,'ampliado'); save(s,'estrito'); save(p,'pendencias_mantidas');
for name in ['auditoria_pares_atualizada','reconciliacao_varredura']:
 q=read(S/(name+'.csv')); q['ativo_final']=q.id_a.isin(a.id)&q.id_b.isin(a.id); save(q,name)
summary=[]; rare=[]; rng=np.random.default_rng(P['random_seed'])
assert P['bradford_zones']==3, 'Only three Bradford zones supported'
assert P['scenario_order']==['estrito','ampliado'], 'Scenario order affects RNG stream'
assert len(g)==P['expected_counts']['universe'] and len(a)==P['expected_counts']['expanded'] and len(s)==P['expected_counts']['strict']
for sc,d in [('estrito',s),('ampliado',a)]:
 save(pd.crosstab(d.ano_analitico,d.categoria_principal).reindex(range(P['year_start'],P['year_end']+1),fill_value=0).reset_index(),sc+'_temporal')
 for dom,t in [('total',d),('PD',d[d.categoria_principal.isin(P['pd_categories'])]),('AW',d[d.categoria_principal.isin(P['aw_categories'])])]:
  c=t.periodico_canonico.value_counts(); n=len(t); rank=c.rename('artigos').reset_index().sort_values(['artigos','periodico_canonico'],ascending=[False,True],kind='stable').reset_index(drop=True).copy(); rank['acumulado']=rank.artigos.cumsum(); groups=rank.groupby('artigos',sort=False).artigos.sum().cumsum(); bounds=[min(groups,key=lambda x:abs(x-n*k/P['bradford_zones'])) for k in (1,2)]; rank['zona']=np.select([rank.acumulado<=bounds[0],rank.acumulado<=bounds[1]],[1,2],default=3); save(rank,f'{sc}_{dom}_bradford'); z=rank.groupby('zona').artigos.agg(['count','sum']).reset_index(); save(z,f'{sc}_{dom}_zonas'); row=dict(cenario=sc,dominio=dom,n=n,periodicos=len(c),HHI=((c/n)**2).sum(),CR5=c.head(P['cr_top']).sum()/n,desde2020=int((t.ano_analitico>=P['recent_since']).sum()))
  for col,label in [('autores_analise','autores'),('instituicoes_analise','instituicoes')]:
   lists=[set(key(x) for x in arr(v) if isinstance(x,str) and key(x)) for v in t[col]]; counts=collections.Counter(x for l in lists for x in l); edges=collections.Counter(e for l in lists for e in itertools.combinations(sorted(l),2)); G=nx.Graph(); G.add_nodes_from(counts); G.add_weighted_edges_from((u,v,w) for (u,v),w in edges.items()); save(pd.DataFrame(sorted(counts.items(),key=lambda x:(-x[1],x[0])),columns=['nome_chave','artigos']),f'{sc}_{dom}_{label}_produtividade'); save(pd.DataFrame([(u,v,w) for (u,v),w in sorted(edges.items())],columns=['origem','destino','peso']),f'{sc}_{dom}_{label}_arestas'); row.update({label:len(counts),label+'_cobertura':sum(bool(l) for l in lists),label+'_colaboracao':sum(len(l)>1 for l in lists),label+'_densidade':nx.density(G),label+'_componentes':nx.number_connected_components(G)})
  summary.append(row)
 pdx=d[d.categoria_principal.isin(P['pd_categories'])]; aw=d[d.categoria_principal.isin(P['aw_categories'])]; m=len(aw)
 def metrics(t):
  c=t.periodico_canonico.value_counts(); return [len(c),((c/len(t))**2).sum(),c.head(P['cr_top']).sum()/len(t),len(set(x for v in t.autores_analise for x in map(key,arr(v)) if x)),len(set(x for v in t.instituicoes_analise for x in map(key,arr(v)) if x))]
 obs=metrics(aw)
 journals=pdx.periodico_canonico.tolist()
 authors=[set(filter(None,map(key,arr(v)))) for v in pdx.autores_analise]
 institutions=[set(filter(None,map(key,arr(v)))) for v in pdx.instituicoes_analise]
 def sample_metrics(indices):
  c=collections.Counter(journals[i] for i in indices)
  counts=np.array(sorted(c.values(),reverse=True),dtype=np.int64)
  return [len(c),((counts/m)**2).sum(),counts[:P['cr_top']].sum()/m,len(set().union(*(authors[i] for i in indices))),len(set().union(*(institutions[i] for i in indices)))]
 sims=np.array([sample_metrics(rng.choice(len(pdx),m,replace=False)) for _ in range(P['rarefaction_iterations'])]); save(pd.DataFrame(sims,columns=['periodicos','HHI','CR5','autores','instituicoes']),sc+'_rarefacao');
 for i,k in enumerate(['periodicos','HHI','CR5','autores','instituicoes']): rare.append(dict(cenario=sc,indicador=k,AW=obs[i],PD_media=sims[:,i].mean(),q025=np.quantile(sims[:,i],P['quantiles'][0]),q975=np.quantile(sims[:,i],P['quantiles'][1]),p_inferior=(1+(sims[:,i]<=obs[i]).sum())/(P['rarefaction_iterations']+1),p_superior=(1+(sims[:,i]>=obs[i]).sum())/(P['rarefaction_iterations']+1)))
save(pd.DataFrame(summary),'indicadores'); save(pd.DataFrame(rare),'rarefacao_resumo'); print(pd.DataFrame(summary).to_string(index=False)); print(pd.DataFrame(rare).to_string(index=False)); print('autoridade',a.autoridade_reutilizada.value_counts().to_dict()); print('anos',a.ano_analitico.min(),a.ano_analitico.max()); print('pendencias',len(p))
