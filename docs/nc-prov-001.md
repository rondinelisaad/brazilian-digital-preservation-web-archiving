# NC-PROV-001 — Historical authority provenance completeness

## Identification

- Identifier: NC-PROV-001
- Detection date: 2026-12-20
- Remediation date: 2026-12-20
- Affected baseline: v1.0.0-rc5
- Target release: v1.0.1
- Classification: documentary provenance nonconformity
- Severity: high for documentary completeness
- Technical status: REMEDIATED_AND_VALIDATED

## Description

During the systematic audit of the 211 CSV files preserved
in the research baseline, one historical authority source
was found to contain duplicate column headers.

Affected source:

audit/private/decisions/sources/tabela_autoridade_instituicoes_AW_proposta(3).csv

The first and second columns shared the same original header:

instituicao_principal_proposta

The historical recovery script used Python's csv.DictReader,
which represented duplicate headers using a single dictionary
key, silently retaining the last corresponding value.

## Root cause

The historical CSV recovery mechanism assumed that column
headers were unique.

The original source was preserved without modification.
The information loss occurred exclusively in its derived
dictionary representation.

## Scope

- CSV files inspected: 211
- CSV files with duplicate headers: 1
- Duplicate header groups: 1
- Affected source records: 58
- Source columns: 5
- Previously represented fields per affected record: 4
- Records with distinct overwritten values: 40
- Records with identical values in both columns: 18
- Missing records: 0

The original values remained recoverable from the preserved
historical source.

## Corrective action

A shared CSV reader was implemented in scripts/csv_utils.py.

The reader preserves unique headers and disambiguates
duplicate headers using deterministic positional identifiers.

The affected columns are represented as:

- instituicao_principal_proposta__col01
- instituicao_principal_proposta__col02

The identifiers preserve column positions without asserting
an unverified semantic interpretation of the original schema.

The following consumers were updated:

- scripts/recover_decisions.py
- scripts/verify_lineage.py

The derived authority registry was regenerated without
modifying its historical sources.

## Preventive action

An independent authority registry verifier was implemented:

scripts/verify_authority_registry.py

The verifier uses positional CSV parsing independently of
the shared recovery reader.

It verifies:

- completeness of registry records;
- uniqueness of registry record identifiers;
- correspondence between source and derived field counts;
- preservation of individual source values;
- preservation of column positions;
- consistency of decision values;
- absence of unexpected records and fields.

The verifier was integrated into the validate-private
Makefile target immediately after decision recovery.

## Validation results

| Control | Result |
|---|---:|
| Original baseline files verified | 286/286 |
| Historical authority sources | 6/6 |
| Historical authority records | 2293/2293 |
| Historical field values verified | 16001/16001 |
| Structurally corrected records | 58/58 |
| Recovered distinct overwritten values | 40/40 |
| Unaffected authority records | 2235/2235 |
| Scientific regression files | 49/49 |
| Historical snapshots | 24/24 |
| Previous scientific synthetic tests | 8/8 |
| CSV reader synthetic tests | 13/13 |
| Authority verifier synthetic tests | 13/13 |
| Total synthetic tests | 34/34 |
| Stable derived decision files | 5/5 |
| Regression failures | 0 |
| Final validation return code | 0 |

## Fixity and provenance

Original historical source SHA-256:

a7f36f53bcea2620383f40121d0473c435306bed1f0ba5bb84f6a0bf3d14f8dd

Previous derived authority registry SHA-256:

3c40b6ee503c0068c172d5650f8376b4655a7c4694a2c6c6782594c937d17ea5

Corrected derived authority registry SHA-256:

6a13a7520257eb5de9f048b9d531b2e62b15042f9717a7171a790aeed4efa9df

Final integrated validation log SHA-256:

3f3dc26895f6d171ee97d684cf5ee445b45bf06e282dcd54fa4659737377a71e

## Scientific impact assessment

The remediation did not introduce new authority decisions,
change applied authorities, alter corpus membership or
modify the scientific reference files.

All 49 scientific regression comparisons passed according
to the existing regression criteria.

The correction restores documentary completeness without
demonstrated changes to the scientific results.

## Validation environment

- Python: 3.12.13
- NetworkX: 3.6.1
- NumPy: 2.3.5
- Pandas: 2.2.3
- python-dateutil: 4.0.0
- pytz: 2026.6
- tzdata: 2026.6
- PANDAS_COPY_ON_WRITE: 1
- PYTHONWARNINGS: error

## Evidence

The remediation evidence is preserved under:

evidence/nc-prov-001/

This includes the previous and corrected representations,
their checksums, comparison logs, synthetic test logs and
integrated validation logs.

## Limitations

The validation establishes fidelity to the preserved
historical authority sources.

It does not independently establish the semantic correctness
of the original authority decisions.

It does not reconstruct unavailable historical inputs,
constitute an independent replication of the research,
or establish redistribution rights over third-party content.

The remediation evidence remains subject to the research
data redistribution assessment.
