This is a small Python project with pytest tests (`test_cart.py`) and no dependency file. Here's how to run them on every push.

**1. Create `.github/workflows/tests.yml`:**

```yaml
name: Tests

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m pip install pytest
      - run: python -m pytest
```

- `on: push:` with no branch filter runs on pushes to every branch. The `pull_request:` line is optional. It also covers PRs from forks.
- The last step is the same command as in your README.

**2. Put the project on GitHub.** This folder isn't a git repository yet, so you'd need to:
```
git init
git add .
git commit -m "Add cart and CI"
git remote add origin <your-repo-url>
git push -u origin main
```

**3. Check the results.** Open the repo's **Actions** tab. Each push shows a run with a green check or a red X. To block merges on failures, add the `test` job as a required status check under Settings → Branches.

**Optional tweaks:**
- If you add a `requirements.txt` later, use `pip install -r requirements.txt pytest` instead.
- To test several Python versions, add `strategy: matrix: python-version: ["3.10", "3.11", "3.12"]` and use `${{ matrix.python-version }}` in `setup-python`.
- Add `cache: pip` under `setup-python`'s `with:` once you have a requirements file.

I haven't changed any files. If you'd like, I can create the workflow file for you.
