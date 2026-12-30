# Start here: Task 2, Reproducible Release Build

This is the short certificate path. The full assignment is in [`docs/FULL-ASSIGNMENT.md`](docs/FULL-ASSIGNMENT.md), with one Markdown guide per full-assignment step in [`docs/steps/`](docs/steps/README.md).

## Steps

1. **Read the story.** Read the first ten messages in [`evidence/RELEASE-2.14.0-THREAD.md`](evidence/RELEASE-2.14.0-THREAD.md).
2. **Compare the two files.** Inspect the two 2.14.0 uploads in `evidence/upload-1/` and `evidence/upload-2/`. Use `python tools/inspect_artifact.py --help` for the available options. Identify every difference.
3. **Find out which one is live.** Compare both uploads with `evidence/prod-api-01_release-2.14.0.sha256` using the inspector's `--against` option.
4. **Build it twice.** Run `python build.py` twice from the repository root. Compare the resulting fingerprints.
5. **Remove one cause.** Read `build.py`, identify a source of variation, fix it, and show that the difference is gone.
6. **Explain it.** In 6 to 8 sentences, name the live upload, cite fingerprint evidence, and explain why two builds from the same source should produce the same bytes.

## What to submit

- One public GitHub repository link with your commands and results, your `build.py` change, and your explanation.
- Put the title **Task 2: Reproducible Release Build** at the top of your work.
- Paste one repository link that opens without signing in into Task 2 on your Torodo dashboard. Put any additional links in the reviewer note.

## What your reviewer looks for

- The correct live upload is named, with fingerprints as proof.
- One cause of the difference is found and repaired.
- The explanation is in your own words.
