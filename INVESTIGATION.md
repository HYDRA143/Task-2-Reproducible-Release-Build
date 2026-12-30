# Task 2: Reproducible Release Build — 2.14.0 Investigation

## Which upload is in production?

Upload 2, the CI build, is running on `prod-api-01`.

Evidence from `tools/inspect_artifact.py`:

1. Upload 2 has SHA-256 `607c90e4d0dad15c25f5fe59b4458882531de9507f266d3e0b1896a15089848f`.
2. Comparing upload 2 with the production file list reports `same hash 31`, `different hash 0`, and `only in artefact 0`.
3. Comparing upload 1 reports `same hash 3` and `different hash 28`; it also includes two files that are not on the server: `config/local-overrides.json` and `tests/__pycache__/test_app.cpython-310.pyc`.
4. The upload 2 comparison reports one server-only file, `.deployed`. The chat confirms the CI upload was deployed to production at 19:05, after the laptop upload was used on staging at 18:46.

The `.deployed` file is a deployment marker, not an application file from the release archive. Its presence on the server does not contradict upload 2 being the production artefact; all 31 files contained in upload 2 match the server hashes.

## Why did staging report `"debug": true`?

The laptop upload contains `config/local-overrides.json`, whose line 2 sets `"debug": true`. The file's note says it is for local development and must never be shipped.

In `src/kathavan_api/config.py`, lines 19–27 search for `config/local-overrides.json` beside the package or at the release root. Lines 30–35 start with the safe default (`debug: False`) and merge the override file into settings. Consequently, the archive built on the laptop carried its developer-only override into staging. The CI upload omitted this ignored file, which is why the production build did not inherit that setting.

The release thread corroborates the sequence: Lipsa uploaded the laptop build at 18:44, it was deployed to staging at 18:46, and Farhan reported debug enabled at 19:12. CI uploaded its distinct build at 18:51; the deploy bot switched production to release 2.14.0 at 19:05.

## Differences between the two uploads

The `--diff` output reported these kinds of differences:

- The gzip header modification time differs.
- The member sets differ: upload 1 has `config/local-overrides.json` and a compiled test `.pyc` file that upload 2 lacks.
- Archive member order differs.
- All 31 common members have different permission modes (`0o666` vs `0o644`), numeric owners (uid/gid `0/0` vs `1001/1001`), and owner names (empty vs `ci/ci`).
- All common members have different modification times; PAX fractional-time records also differ.
- 22 of 31 common members have different sizes.
- 28 of 31 common member contents differ. Text files from the Windows upload have CRLF line endings, while the CI versions use LF. `BUILD-INFO.json` also differs in `build_id`, `builder`, `built_at`, `python`, and `source_root`; the `MANIFEST.json` differs because those inputs differ. Compiled `.pyc` files also differ.

These are not merely two filenames for identical bytes: the uploads differ both in content and in archive metadata, so a version string alone cannot identify the release.
