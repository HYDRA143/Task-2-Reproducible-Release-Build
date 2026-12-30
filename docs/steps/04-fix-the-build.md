# Step 4: Fix reproducibility

Use the differences reported by `verify_repro.py` as a checklist. Change one cause at a time, rerun the diagnostic after each fix, and commit each focused change with a descriptive message. Continue until the output ends with `RESULT: IDENTICAL`; the assignment expects at least five fix commits.

Keep the release rules in `docs/FULL-ASSIGNMENT.md` in view. In particular, keep the artefact contents limited to the required release files, derive the source date from the release source (or `SOURCE_DATE_EPOCH` when set), preserve the tidy step, and write build provenance outside the artefact to `dist/build-record.json`.
