# Step 5: Normalize line endings

1. Add `.gitattributes` so repository text files check out with LF line endings on Windows and other systems.
2. Make `build.py` produce the same artefact bytes when an input text file has CRLF line endings.
3. Include this protection in the reproducibility tests and verify it using the tools described in the full assignment.

Do not rely on workflow environment variables such as `TZ` or `PYTHONHASHSEED` to make the build reproducible.
