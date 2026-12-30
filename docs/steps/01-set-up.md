# Step 1: Set up the repository

1. Create a public GitHub repository, for example `kathavan-api-repro`.
2. Use the project files at this repository's root, including the hidden `.github/` directory and `.gitignore`.
3. Make the first commit with the starter code unchanged, then push it.
4. Wait for the `reproducible-build` workflow to finish. Its `compare` job is expected to fail on the original build.
5. Save the URL of that failed run; it is the "before" evidence used later.

Do not make build fixes before capturing the initial failed run.
