Create `.github/workflows/test.yml` with the content below. Push it, and the tests run on every push.

這個專案是純 Python，用 `pytest`，沒有 `requirements.txt`，也沒有第三方 import。

**Steps:**

1. Create the folder and file `.github/workflows/test.yml`:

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

2. `git init`, if you haven't. This folder isn't a git repo yet.
3. Commit the file and push it to a GitHub repo.
4. Open the repo's **Actions** tab. The `test` run appears there.

**Notes:**
- `python -m pytest` is the same command your README uses.
- `python-version: "3.12"` is my guess. Change it to the version you use locally.
- If you later add dependencies, put them in `requirements.txt` and change the install step to `pip install pytest -r requirements.txt`.

**Next:** run `git init` in this folder (about 10 seconds).
