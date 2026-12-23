這是純 Python 專案，用 pytest 跑測試，沒有 `requirements.txt`，目前也沒有 `.github/` 目錄，而且這個資料夾還不是 git repo。

## 做法

**1. 建立 workflow 檔**

路徑固定是 `.github/workflows/test.yml`，內容如下：

```yaml
name: Tests

on:
  push:          # 每次 push 都跑（任何分支）
  pull_request:  # 選配：PR 也跑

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

- `on: push` 不加 `branches:` 篩選，所有分支的 push 都會觸發。只想跑 main 的話，加上 `branches: [main]`。
- 安裝步驟用 `pip install pytest`，是因為專案沒有 `requirements.txt`。之後有第三方套件的話，可以改成 `pip install -r requirements.txt`，並在 `setup-python` 加上 `cache: pip`。
- 測試指令和 README 寫的一樣，都是 `python -m pytest`。

**2. 把專案變成 git repo 並推到 GitHub**

目前不是 git repo，所以要先做這幾步：

```bash
git init
git add .
git commit -m "init"
gh repo create <名稱> --private --source=. --push
```

（也可以先在 GitHub 網頁建空 repo，再用 `git remote add origin ...` 和 `git push -u origin main`。）

**3. 驗證**

- push 之後到 repo 的 **Actions** 分頁，會看到 "Tests" 在跑。
- 也可以用 `gh run list` 和 `gh run watch` 在終端機看結果。

## 可選的加強

- **擋住沒過測試的合併**：在 GitHub 的 Settings → Branches 設 branch protection，把 "Tests" 設為 required status check。
- **多版本測試**：加 `strategy.matrix.python-version: ["3.10", "3.11", "3.12"]`。

要我把 `test.yml` 建起來，或幫你把專案初始化成 repo 並推上去嗎？你說可以再動手。
