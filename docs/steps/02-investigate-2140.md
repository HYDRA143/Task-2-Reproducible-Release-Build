# Step 2: Investigate release 2.14.0

1. Read the release discussion in `evidence/RELEASE-2.14.0-THREAD.md`.
2. Inspect both uploaded artefacts:

   ```sh
   python tools/inspect_artifact.py evidence/upload-1/kathavan-api-2.14.0.tar.gz
   python tools/inspect_artifact.py evidence/upload-2/kathavan-api-2.14.0.tar.gz
   python tools/inspect_artifact.py evidence/upload-1/kathavan-api-2.14.0.tar.gz --show BUILD-INFO.json
   python tools/inspect_artifact.py evidence/upload-2/kathavan-api-2.14.0.tar.gz --show BUILD-INFO.json
   python tools/inspect_artifact.py --diff evidence/upload-1/kathavan-api-2.14.0.tar.gz evidence/upload-2/kathavan-api-2.14.0.tar.gz
   ```
3. Compare each artefact to the production file-hash list:

   ```sh
   python tools/inspect_artifact.py evidence/upload-1/kathavan-api-2.14.0.tar.gz --against evidence/prod-api-01_release-2.14.0.sha256
   python tools/inspect_artifact.py evidence/upload-2/kathavan-api-2.14.0.tar.gz --against evidence/prod-api-01_release-2.14.0.sha256
   ```
4. Create `INVESTIGATION.md`. Name the upload running on production and include at least three pieces of copied tool evidence. Explain the server-only file, trace staging's `"debug": true` to the exact file and code lines, and list every kind of difference between the uploads.
