This is a small Python project that uses pytest and has no third-party dependencies. It has no git repo yet and no `.github` folder.

**1. Put the project on GitHub.** Run `git init` and commit the files. Create a GitHub repo, then add it as the remote and push.

**2. Add a workflow file at `.github/workflows/test.yml`:**

```yaml
name: Tests

on: [push]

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

**3. Push.** GitHub runs the workflow on every push to any branch. Results show up in the repo's **Actions** tab, and a failing test marks the commit with a red ✗.

Optional extras:
- To run on pull requests as well, use `on: [push, pull_request]`.
- To test several Python versions, add `strategy: matrix: python-version: ["3.10", "3.11", "3.12"]`. Then use `${{ matrix.python-version }}` in the setup step.
- If you add dependencies later, put them in `requirements.txt`. Then replace `pip install pytest` with `pip install -r requirements.txt pytest`.
- To block merges when tests fail, turn on branch protection and require the `test` check.

I haven't changed anything. Tell me if you want me to create the workflow file.
