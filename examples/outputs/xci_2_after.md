**Create `.github/workflows/test.yml` with the content below, then commit and push.** I haven't changed any files.

```yaml
name: tests
on: push

jobs:
  test:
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
1. Make the folder `.github/workflows/` in the project root. It doesn't exist yet.
2. Save the YAML above as `.github/workflows/test.yml`.
3. Run `git add .github && git commit -m "Add CI" && git push`.
4. Open the repo's **Actions** tab on GitHub. The `tests` run appears there.

**Notes from reading the project:**
- The test command comes from your README (`python -m pytest`).
- `cart.py` and `test_cart.py` import nothing outside the standard library. The only install needed is `pytest`.
- This folder isn't a git repo yet. Before step 3, run `git init`, add a GitHub remote, and push once.
- `on: push` runs on every branch. To run only on `main`, change it to `on: { push: { branches: [main] } }`.
- The Python version is my guess. Change `3.12` to whatever you use locally.

**Next (2 minutes):** run `git init` in the project folder.
