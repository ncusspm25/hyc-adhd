這個專案很小，只有 `cart.py`、`test_cart.py` 和 README，用 pytest（`python -m pytest`），沒有 `requirements.txt`，也還沒有 `.github/`。

做法是新增一個 workflow 檔：`.github/workflows/test.yml`。內容大致如下：

```yaml
name: Tests

on:
  push:            # 每次 push 都跑
  pull_request:    # 順便讓 PR 也跑（可選）

jobs:
  pytest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m pip install pytest
      - run: python -m pytest
```

**步驟**
1. 建立 `.github/workflows/test.yml`，貼上上面的內容。
2. 專案目前不是 git repo，所以要先 `git init`，再建立 GitHub repo 並設定 remote。
3. `git add . && git commit`，然後 `git push`。
4. 到 GitHub repo 的 **Actions** 分頁就能看到執行結果。

**補充**
- 只想在特定分支跑，可以改成 `push: branches: [main]`。
- 目前測試只依賴 pytest，所以直接 `pip install pytest` 就夠了。之後如果有其他套件，建議加 `requirements.txt`，並把安裝步驟改成 `pip install -r requirements.txt`。
- 想在 push 失敗時擋住合併，可以到 GitHub 的 Branch protection 把這個 job 設為 required check。

需要的話，我可以幫你建立這個檔案（以及 `git init`）。
