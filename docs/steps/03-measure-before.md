# Step 3: Measure the current build

Run the reproducibility diagnostic before changing `build.py`:

```sh
python tools/verify_repro.py
```

Save its complete output as `repro-before.txt` and commit it. The before report is evidence for the causes fixed in the next step; do not overwrite it with later output.
