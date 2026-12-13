import csv,json,hashlib,collections,argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--output',type=Path,default=Path('audit/private/search'));a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
def save(name,rows):
 with (a.output/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';');w.writeheader();w.writerows(rows)
with a.source.open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f,delimiter=';'))
assert len(rows)==2021 and len({r['id'] for r in rows})==2021
links=[]; queries={}; sources=collections.Counter(); terms=collections.Counter(); dates=collections.Counter(); missing=0
for r in rows:
 fs=json.loads(r['fontes'] or '[]');sources.update(set(fs));terms.update(set(json.loads(r['termos_recuperacao'] or '[]')));dates.update(set(x[:10] for x in json.loads(r['data_coleta'] or '[]')))
 qs=json.loads(r['consultas'] or '[]');missing+=not qs
 for q in qs:
  raw=json.dumps(q,ensure_ascii=False,sort_keys=True) if isinstance(q,dict) else q
  if isinstance(q,dict): base='openalex';kind='api_parameters'
  elif q.startswith(('cites:','openalex_id:')):base='openalex';kind='snowball_filter'
  elif 'TITLE-ABS-KEY' in q:base='scopus';kind='query_syntax'
  elif 'TS=' in q:base='web_of_science';kind='query_syntax'
  else:
   candidates=set(fs)&{'scielo','brapci'};base=next(iter(candidates)) if len(candidates)==1 else 'unresolved';kind='phrase_inferred' if len(candidates)==1 else 'phrase_ambiguous'
  key=hashlib.sha256(raw.encode()).hexdigest();queries[(key,base,kind)]=raw
  links.append(dict(id=r['id'],query_id=key,base=base,evidence=kind,record_sources=r['fontes'],record_dates=r['data_coleta']))
links=[dict(t) for t in sorted(set(tuple(r.items()) for r in links))];counts=collections.Counter((r['query_id'],r['base'],r['evidence']) for r in links)
save('query_registry.csv',[dict(query_id=k[0],base=k[1],evidence=k[2],query=v,records=counts[k]) for k,v in sorted(queries.items())]);save('record_query_links.csv',links)
for name,c in [('source_coverage',sources),('terms',terms),('collection_dates',dates)]:save(name+'.csv',[dict(value=k,records=v) for k,v in sorted(c.items())])
summary=dict(source_sha256=hashlib.sha256(a.source.read_bytes()).hexdigest(),records=len(rows),missing_queries=missing,query_registry_rows=len(queries),distinct_query_texts=len({k[0] for k in queries}),links=len(links),sources=dict(sources),query_types=dict(collections.Counter(k[2] for k in queries)),dates=dict(sorted(dates.items())))
(a.output/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2,sort_keys=True)+'\n');print(json.dumps(summary,ensure_ascii=False,indent=2,sort_keys=True))
