# Produção científica brasileira sobre preservação digital e arquivamento da Web (2010–2025)

**Versão 1.0.1 — candidata à publicação.** Baseline científico: 1.0.0-rc5.

Estudo bibliométrico de artigos de periódicos com afiliação institucional brasileira. Universo deduplicado: 2.021 registros bibliográficos; cenário ampliado: 696 registros, incluindo 79 pendências; cenário estrito: 617 artigos elegíveis. O conjunto de dados candidato separado contém 536 registros (86,87% do estrito) e não substitui os insumos analíticos congelados.

## Testes públicos

Ambiente de referência: Python 3.12.13. Em macOS ou Linux, com Git e Make:

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-lock.txt
    python -m pip check
    PANDAS_COPY_ON_WRITE=1 PYTHONWARNINGS=error make test PYTHON=python

## Reprodutibilidade

A validação integrada local de 20 de dezembro de 2026 confirmou 14/14 componentes científicos idênticos à RC5, aprovação das 49 comparações de referência, dos oito testes sintéticos e da validação de linhagem e decisões. Um novo ambiente virtual local também passou nos oito testes. A regressão segue as regras de normalização e tolerâncias numéricas implementadas.

A reprodução integral requer acesso autorizado aos insumos privados congelados, correções temporais, autoridades, registros históricos e resultados de referência. Nesse ambiente privado, executar:

    PANDAS_COPY_ON_WRITE=1 PYTHONWARNINGS=error make validate-private PYTHON=python

O pacote público isolado não reproduz os 49 resultados. Não são executadas novas buscas bibliográficas. A replicação documental independente e a recuperação integral das buscas originais não foram demonstradas.

## Elegibilidade científica

O acesso aberto não constitui critério de inclusão ou exclusão. A elegibilidade depende dos critérios temáticos, temporais, documentais e geográficos. Disponibilidade do texto integral e direitos de redistribuição são dimensões independentes. REVIEW_REQUIRED refere-se à redistribuição, não à elegibilidade científica.

## Documentação

- [Parâmetros metodológicos](docs/methodology-parameters.md)
- [Ambiente computacional](docs/reproducibility-environment-rc5.md)
- [Resumo da validação](docs/validation-summary-v1.0.1.md)
- [Disponibilidade dos dados](docs/data_availability.md)
- [Controles de publicação](docs/release-checklist.md)

## Citação e licenciamento

Versão anterior 1.0.0: DOI 10.5281/zenodo.25160710. DOI conceitual: 10.5281/zenodo.25160709. DOI específico da versão 1.0.1 pendente. Consultar CITATION.cff.

A publicação permanece condicionada aos controles e à confirmação dos direitos. Consultar LICENSE, LICENSE_SCOPE.md e DATA_LICENSE.md. Não são concedidos direitos de terceiros.

Autor: Rondineli Gama Saad.
