import pandas as pd
import numpy as np


def apply_temporal(a, temporal, year_start, year_end):
    assert temporal.index.is_unique
    assert set(temporal.index) <= set(a.id)

    indexed = pd.to_numeric(a.ano, errors='coerce')

    publication = pd.to_numeric(
        a.data_publicacao.str[:4],
        errors='coerce'
    )

    base = indexed.fillna(publication)

    proposed = pd.to_numeric(
        a.id.map(temporal.ano_proposto),
        errors='coerce'
    )

    mask = a.id.isin(temporal.index)

    assert proposed[mask].notna().all()

    assert (
        base[mask] ==
        pd.to_numeric(
            a.id.map(temporal.ano_analitico)[mask]
        )
    ).all()

    analytical = proposed.fillna(base).astype('Int64')

    assert analytical.notna().all()
    assert analytical.between(year_start, year_end).all()

    return a.assign(
        ano_analitico=analytical,
        origem_ano_analitico=np.where(
            mask,
            'override_proposto',
            np.where(
                indexed.notna(),
                'ano_bibliografico',
                'data_publicacao'
            )
        ),
        status_validacao_temporal=a.id.map(
            temporal.status
        ).fillna('SEM_DIVERGENCIA_REGISTRADA')
    )
