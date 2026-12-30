# Step 8: Document the fixes

Create `REPRODUCIBILITY.md` with:

- A table row for each source of build difference.
- For each row: what varied, the line from `repro-before.txt` or `--diff` output that demonstrated it, the fix, and a link to the commit that fixed it.
- At least nine separate sources of difference, as required by the acceptance criteria.
- A short **How to check a release** section with the exact commands to rebuild version 2.15.0 and compare it with `SHA256SUMS`.

Ensure `dist/build-record.json` records the builder, build time, Python version, artefact SHA-256, and git commit (or `null` when no git commit is available); it belongs beside the artefact, not inside it.
