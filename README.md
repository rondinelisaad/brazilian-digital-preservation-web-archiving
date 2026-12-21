# Brazilian digital preservation and web archiving (2010–2025)

**Version 1.0.1 — candidate for publication.** Scientific baseline: 1.0.0-rc5.

Bibliometric study of journal articles with Brazilian institutional affiliations. The deduplicated universe contains 2,021 bibliographic records; the expanded scenario contains 696 records, including 79 pending records; the strict scenario contains 617 eligible articles. The separate candidate dataset contains 536 records (86.87% of the strict corpus) and does not replace the frozen analytical inputs.

## Public checks

Reference runtime: Python 3.12.13. On macOS or Linux, with Git and Make:

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-lock.txt
    python -m pip check
    PANDAS_COPY_ON_WRITE=1 PYTHONWARNINGS=error make test PYTHON=python

## Reproducibility

Integrated local validation on 20 December 2026 confirmed 14/14 scientific components identical to RC5, 49/49 reference comparisons passed, 8/8 synthetic tests passed, and successful lineage and decision validation. A newly created local virtual environment also passed all eight tests. Regression comparisons follow the implemented normalization and numerical tolerances.

Full reproduction requires authorized frozen private inputs, temporal overrides, authorities, historical records and reference outputs. In that private environment run:

    PANDAS_COPY_ON_WRITE=1 PYTHONWARNINGS=error make validate-private PYTHON=python

The public package alone cannot reproduce the 49 outputs. No new database searches are executed. Independent documentary replication and full recovery of original searches have not been demonstrated.

## Scientific eligibility

Open access is not an inclusion or exclusion criterion. Eligibility depends on thematic, temporal, document-type and geographic criteria. Full-text availability and redistribution rights are separate dimensions. REVIEW_REQUIRED concerns redistribution, not scientific eligibility.

## Documentation

- [Portuguese documentation](README.pt-BR.md)
- [Methodological parameters](docs/methodology-parameters.md)
- [Computational environment](docs/reproducibility-environment-rc5.md)
- [Validation summary](docs/validation-summary-v1.0.1.md)
- [Data availability](docs/data_availability.md)
- [Release checklist](docs/release-checklist.md)

## Citation and licensing

Previous version 1.0.0: DOI 10.5281/zenodo.25160710. Concept DOI: 10.5281/zenodo.25160709. The version-specific DOI for 1.0.1 is pending. See CITATION.cff.

Publication remains conditional on release controls and rights clearance. See LICENSE, LICENSE_SCOPE.md and DATA_LICENSE.md. No third-party redistribution rights are granted.

Author: Rondineli Gama Saad.
