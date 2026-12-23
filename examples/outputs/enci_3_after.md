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
2. Save the YAML above as `test.yml` in that folder.
3. The folder isn't a git repo yet. Run `git init`, then add a GitHub remote.
4. Commit and push.
5. Open the repo's **Actions** tab on GitHub. The `tests` run shows up there.

**Why it looks like this:**
- `python -m pytest` comes from your README.
- `cart.py` and `test_cart.py` import only each other, so the only thing to install is `pytest`. There's no `requirements.txt`.
- `on: push` runs on every push to any branch. Add `pull_request` if you also want it on PRs.
- The Python version `3.12` is my guess. Change it to the version you use locally.

**Next:** run `python -m pytest` locally once to confirm it passes before you push.
