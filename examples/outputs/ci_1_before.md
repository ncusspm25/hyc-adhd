這是純 Python 專案，只有 `cart.py` 和 `test_cart.py`，用 pytest 跑測試。目前沒有 `.github/` 目錄，也沒有 `requirements.txt`。

## 做法

1. 建立檔案 `.github/workflows/test.yml`，內容如下：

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

2. 把專案推到 GitHub（目前這個資料夾還不是 git repo，要先 `git init`、commit，再加 remote 後 push）。
3. 把 workflow 檔 commit 並 push。GitHub 會自動偵測 `.github/workflows/` 底下的 YAML，之後每次 push 都會觸發。
4. 到 repo 的 **Actions** 分頁查看執行結果。

## 說明

- `on: push:` 不加分支限制，代表任何分支的 push 都會跑。如果只想跑 `main`，改成 `push: { branches: [main] }`。
- 我另外加了 `pull_request`，這樣 PR 也會跑測試。不需要的話可以刪掉。
- 目前只有 pytest 一個依賴，所以直接 `pip install pytest`。之後依賴變多，建議加 `requirements.txt`，並把安裝步驟改成 `pip install -r requirements.txt`。
- Python 版本請改成你實際使用的版本。想測多個版本，可以加 `strategy.matrix`。
- 如果想讓測試失敗時擋住合併，到 GitHub 的 Settings → Branches 設定 branch protection，把這個 job 設為 required check。

要我把 workflow 檔建出來嗎？
