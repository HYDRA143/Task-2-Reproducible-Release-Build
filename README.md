# kathavan-api

Catalogue API and web player shell for the Kathavan audio app. Kathavan Audio Pvt Ltd is a fictional company created for a Torodo internship task.

Python 3.9 or newer; standard library only.

## Run locally

```sh
cd src
python -m kathavan_api
```

Then open http://127.0.0.1:8000/ or http://127.0.0.1:8000/healthz.

## Run tests

```sh
python -m unittest discover -s tests -v
```

## Build a release artefact

```sh
python build.py
```

The artefact is written to `dist/kathavan-api-<version>.tar.gz`.

## Reproducible build

Release 2.15.0 SHA-256:

```text
e580a9f1601ef89ba5330c675f280c225efe3bce9eb635da32e2fa042f9a5658  kathavan-api-2.15.0.tar.gz
```

The [passing reproducible-build workflow](https://github.com/HYDRA143/Task-2-Reproducible-Release-Build/actions/runs/52703560400) prints the same digest on Linux and Windows and reports `IDENTICAL`. The [initial before run](https://github.com/HYDRA143/Task-2-Reproducible-Release-Build/actions/runs/52703039221) fails at the cross-platform comparison, as expected.

Output of `python tools/inspect_artifact.py dist/kathavan-api-2.15.0.tar.gz`:

```text
file        dist/kathavan-api-2.15.0.tar.gz
size        8268 bytes
sha256      e580a9f1601ef89ba5330c675f280c225efe3bce9eb635da32e2fa042f9a5658
tar sha256  f67fac727e2a10869ea11a0f8f8bae16fdd60bc01e6b38eb1490b25b1ced2b65   (uncompressed tar stream)
gzip header mtime=1796860800 (2026-12-10 00:00:00 UTC) filename=None os=255
members     20

mode      uid/gid   uname/gname      mtime (UTC)                size  sha256        name
0o644     0/0       -/-              2026-12-10 00:00:00 UTC      83  b7767c22450c  kathavan-api-2.15.0/BUILD-INFO.json
0o644     0/0       -/-              2026-12-10 00:00:00 UTC    1973  681e2bed74b7  kathavan-api-2.15.0/MANIFEST.json
0o644     0/0       -/-              2026-12-10 00:00:00 UTC       7  c90c30582907  kathavan-api-2.15.0/VERSION
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     674  1e4ff872edfe  kathavan-api-2.15.0/kathavan_api/__init__.py
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     523  2c5bd09b73a6  kathavan-api-2.15.0/kathavan_api/__main__.py
0o644     0/0       -/-              2026-12-10 00:00:00 UTC    3859  88023cbf5cfe  kathavan-api-2.15.0/kathavan_api/app.py
0o644     0/0       -/-              2026-12-10 00:00:00 UTC    1468  881b34fdb04d  kathavan-api-2.15.0/kathavan_api/catalogue.py
0o644     0/0       -/-              2026-12-10 00:00:00 UTC    1353  e25b5e3202d2  kathavan-api-2.15.0/kathavan_api/config.py
0o644     0/0       -/-              2026-12-10 00:00:00 UTC   14031  a2d5951bcd25  kathavan-api-2.15.0/kathavan_api/data/catalogue-seed.json
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     551  dc85e71096b3  kathavan-api-2.15.0/kathavan_api/i18n.py
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     217  98c20572081b  kathavan-api-2.15.0/kathavan_api/locale/en.json
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     336  1d164a2173c8  kathavan-api-2.15.0/kathavan_api/locale/hi.json
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     320  095dc364ffa6  kathavan-api-2.15.0/kathavan_api/static/icons/logo.png
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     109  311a9249f82f  kathavan-api-2.15.0/kathavan_api/static/icons/pause.png
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     165  43908426e707  kathavan-api-2.15.0/kathavan_api/static/icons/play.png
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     694  2288453faee8  kathavan-api-2.15.0/kathavan_api/static/player.css
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     347  552276e27f64  kathavan-api-2.15.0/kathavan_api/static/player.js
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     285  569a86c3669b  kathavan-api-2.15.0/kathavan_api/templates/error.html
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     840  a5d7feb376d3  kathavan-api-2.15.0/kathavan_api/templates/index.html
0o644     0/0       -/-              2026-12-10 00:00:00 UTC     277  5ffae9d9a0e1  kathavan-api-2.15.0/kathavan_api/templates/series.html
```

## Project layout

- `src/kathavan_api/`: API, templates, static assets and locale data.
- `tests/`: application tests.
- `tools/`: release inspection and reproducibility utilities.
- `config/`: developer-local configuration.
- `.github/workflows/`: CI workflow.
- `evidence/`: supplied release investigation evidence.
- `docs/steps/`: individual guides for the full assignment steps.

For the certificate path, start with [START-HERE.md](START-HERE.md). The complete assignment is in [docs/FULL-ASSIGNMENT.md](docs/FULL-ASSIGNMENT.md), with a step-by-step index at [docs/steps/README.md](docs/steps/README.md).
