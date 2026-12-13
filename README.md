# Brazilian digital preservation and web archiving (2010–2025)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25160710.svg)](https://doi.org/10.5281/zenodo.25160710)

**1.0.0 — publication HOLD / publicação condicionada.**

Bibliometric study of journal articles with Brazilian institutional affiliations. The analytical baseline comprises 2,021 deduplicated records, 696 expanded and 617 strict articles. The separate candidate dataset contains 536 bibliographic records (86.87% of the strict corpus). It is not the analytical input.

## Run public checks

Python 3.13, Git and GNU Make are recommended. On macOS or Linux:

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make test
```

Full reproduction requires the authorized private repository, frozen inputs, reference results and decision files. In that repository run `make validate-private`. The public package alone cannot reproduce the 49 reference outputs. No new database searches are executed by this command.

See [methodology](docs/methodology-parameters.md), [data availability](docs/data_availability.md), [release checklist](docs/release-checklist.md) and [Portuguese documentation](README.pt-BR.md). Citation metadata: `CITATION.cff`. No DOI assigned. See `LICENSE`, `LICENSE_SCOPE.md` and `DATA_LICENSE.md`; publication remains on hold.

## Scientific eligibility / Elegibilidade científica

Open access is not a scientific inclusion or exclusion criterion. Eligibility depends on thematic relevance to digital preservation and/or web archiving and the temporal, document-type and geographic criteria. Full-text availability and redistribution rights are independent dimensions. REVIEW_REQUIRED concerns redistribution, not scientific eligibility.

Responsável / Author: Rondineli Gama Saad.
