from pathlib import Path
import pandas as pd
from pandas.testing import assert_frame_equal

def normalize(d, name):
    if name.endswith('_bradford.csv'):
        assert d.acumulado.equals(
            d.artigos.cumsum()
        ), 'Invalid cumulative counts'

        d = d.sort_values(
            ['artigos', 'periodico_canonico'],
            ascending=[False, True]
        ).assign(
            acumulado=lambda df: df.artigos.cumsum()
        )

    elif 'nome_chave' in d:
        d = d.sort_values('nome_chave')

    elif 'origem' in d:
        d = d.sort_values(['origem', 'destino'])

    return d.reset_index(drop=True)


def compare(a,b,name):
    assert_frame_equal(normalize(a,name),normalize(b,name),check_exact=False,rtol=1e-10,atol=1e-12)

def main():
    r=Path(__file__).resolve().parents[1]/'results'
    ref={p.name for p in (r/'reference').glob('*.csv')}; gen={p.name for p in (r/'generated').glob('*.csv')}
    assert len(ref)==49 and ref==gen, (len(ref),ref-gen,gen-ref)
    for name in sorted(ref):
        compare(*(pd.read_csv(r/f/name,sep=';') for f in ('reference','generated')),name)
        print('PASS',name)
    a,s,g=[pd.read_csv(r/'generated'/f,sep=';') for f in ('ampliado.csv','estrito.csv','universo_rastreavel.csv')]
    assert [len(x) for x in (a,s,g)]==[696,617,2021]
    assert all(x.id.is_unique and x.id.notna().all() for x in (a,s,g))
    assert set(s.id)<=set(a.id)<=set(g.id)
    assert a.ano_analitico.between(2010,2025).all()
    print('TOTAL_FILES=49\nPASSED=49\nFAILED=0\nVALIDATION_STATUS=PASSED')
if __name__=='__main__': main()
