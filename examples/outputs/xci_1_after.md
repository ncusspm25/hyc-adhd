Create `.github/workflows/test.yml` with the content below, then commit and push it. I haven't changed any files.

The project is plain Python. It has `cart.py` and `test_cart.py`, and the tests run with `python -m pytest`. There is no `requirements.txt` and no existing workflow.

1. Create the file `.github/workflows/test.yml`:

```yaml
name: tests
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

2. Run `git init` first, since this folder isn't a git repo yet. Then run `git add .github && git commit -m "add CI" && git push`.
3. Open the repo's **Actions** tab on GitHub. A run named `tests` appears after each push.

- **Pull requests:** `on: push` covers pushes only. To also run on PRs, use `on: [push, pull_request]`.
- **Dependencies:** `pip install pytest` is enough today. If you add dependencies later, put them in `requirements.txt` and change that step to `pip install -r requirements.txt pytest`.
- **Python version:** I picked 3.12 without checking what you use locally. Change it to match.

**Next:** paste the YAML into `.github/workflows/test.yml`. It takes about 1 minute.
