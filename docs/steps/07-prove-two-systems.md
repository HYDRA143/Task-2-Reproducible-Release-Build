# Step 7: Prove the build on two systems

1. Push the changes and wait for the Linux and Windows jobs in `reproducible-build`.
2. Confirm both jobs report the same SHA-256 and that the `compare` job prints `IDENTICAL`.
3. Build locally and confirm the local hash matches CI.
4. Generate and commit `SHA256SUMS`:

   ```sh
   python tools/hash_dist.py > SHA256SUMS
   ```
5. Save the complete final output of `python tools/verify_repro.py` as `repro-after.txt`.

The workflow must not set `PYTHONHASHSEED`, `SOURCE_DATE_EPOCH`, or `TZ`.
