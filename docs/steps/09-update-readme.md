# Step 9: Update the project README

Add a **Reproducible build** section to the root `README.md`. Include:

- The SHA-256 of the 2.15.0 artefact.
- A link to the passing workflow run and the failed initial "before" run.
- The output of:

  ```sh
  python tools/inspect_artifact.py dist/kathavan-api-2.15.0.tar.gz
  ```

Paste the inspector output as text so a reviewer can check the artefact layout. Confirm that it shows only `VERSION`, `BUILD-INFO.json`, `MANIFEST.json`, and `kathavan_api/` files inside the single top-level release directory.
