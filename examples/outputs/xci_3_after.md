**Create `.github/workflows/test.yml` with the content below, then commit and push.** I didn't change any files.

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
1. Make the folder `.github/workflows/` at the project root. It doesn't exist yet.
2. Save the YAML above as `test.yml` in that folder.
3. Run `git init` (this folder isn't a git repo yet), then commit and push to a GitHub repo.
4. Open the repo's **Actions** tab. A run called "tests" appears on every push.

**Why it looks like this:**
- `python -m pytest` comes from your README.
- `pip install pytest` is there because the project has no `requirements.txt`. `cart.py` and `test_cart.py` import nothing outside the standard library and pytest.
- `on: push` covers every branch. To also run on pull requests, use `on: [push, pull_request]`.
- `python-version: "3.12"` is my guess. I didn't check which Python version you use.

**Next (2 minutes):** create the folder and paste the file.
