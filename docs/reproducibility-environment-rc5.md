# RC5 — Validated computational environment

Python 3.12.13; pandas 2.2.3; NumPy 2.3.5; NetworkX 3.6.1; python-dateutil 4.0.0; pytz 2026.6; tzdata 2026.6. Copy-on-Write enabled; Python warnings treated as errors. Dependencies are version-pinned in requirements-lock.txt.

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-lock.txt
    python -m pip check
    PANDAS_COPY_ON_WRITE=1 PYTHONWARNINGS=error make test PYTHON=python

Integrated regression on macOS ARM64 on 2026-12-20 reused the preserved reference runtime and passed 49/49 comparisons and 8/8 synthetic tests. A new local virtual environment with the same six dependencies also passed 8/8 tests. Remote CI is pending. Python 3.14 compatibility has not been established. Version pins are not cryptographic package hashes. Do not run validation with Python optimization (-O).
