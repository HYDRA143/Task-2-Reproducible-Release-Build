# Step 6: Add build tests

Create `tests/test_build.py` with at least these meaningful checks:

1. Building in two different temporary directories produces the same SHA-256.
2. The release artefact contains only the files allowed by the release rules: no `__pycache__`, tests, tools, `config/`, or `build.py`.
3. Every `MANIFEST.json` path uses `/`, and each recorded SHA-256 matches the corresponding artefact member's bytes.

Run the test suite locally and ensure the CI workflow runs these tests too.
