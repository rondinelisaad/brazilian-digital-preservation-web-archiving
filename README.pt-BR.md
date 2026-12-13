# Produção científica brasileira sobre preservação digital e arquivamento da Web (2010–2025)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25160710.svg)](https://doi.org/10.5281/zenodo.25160710)
**1.0.0 — publication HOLD / publicação condicionada.**

Estudo bibliométrico de artigos de periódicos com afiliação institucional brasileira. Universo deduplicado: 2.021 registros; cenário ampliado: 696; estrito: 617. O dataset candidato separado contém 536 registros (86,87% do estrito), não substituindo os insumos analíticos.

## Execução local

Em macOS ou Linux, com Python 3.13, Git e Make:

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make test
```

A reprodução integral requer o repositório privado autorizado, insumos congelados, referências e decisões. Nesse repositório execute `make validate-private`. O pacote público isolado não reproduz os 49 resultados de referência. O comando não realiza novas buscas bibliográficas.

Consulte [metodologia](docs/methodology-parameters.md), [disponibilidade](docs/data_availability.md) e [checklist](docs/release-checklist.md). Metadados de citação em `CITATION.cff`. DOI não atribuído; configuração de licenças aprovada condicionalmente; publicação suspensa.

## Scientific eligibility / Elegibilidade científica

O acesso aberto não constitui critério de inclusão ou exclusão científica. A elegibilidade depende da pertinência temática à preservação digital e/ou ao arquivamento da Web e dos critérios temporais, documentais e geográficos. A disponibilidade do texto integral e os direitos de redistribuição são dimensões independentes. O status REVIEW_REQUIRED diz respeito à redistribuição, não à elegibilidade científica.

Responsável / Author: Rondineli Gama Saad.
