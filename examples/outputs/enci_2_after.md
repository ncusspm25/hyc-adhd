**Fix:** Create `.github/workflows/test.yml` with the content below, then commit and push. I didn't change any files.

```yaml
name: test
on: push

jobs:
  pytest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install pytest
      - run: python -m pytest
```

**Steps:**
1. Create the folder `.github/workflows/` at the project root. It doesn't exist yet.
2. Save the YAML above as `.github/workflows/test.yml`.
3. This folder isn't a git repo yet, so run `git init`. Then add a GitHub remote.
4. Commit and push. Open the repo's **Actions** tab to see the run.

**Why this shape:**
- The README says to run tests with `python -m pytest`, so the workflow uses the same command.
- There's no `requirements.txt` or `pyproject.toml`, so `pip install pytest` is the only install step. `test_cart.py` imports only `cart`.
- `on: push` runs on every branch. To limit it to `main`, use `on: { push: { branches: [main] } }`.
- The Python version is my choice. I didn't find a version requirement in the project.

**Next:** Do step 1 and 2 now. It takes about 2 minutes.
