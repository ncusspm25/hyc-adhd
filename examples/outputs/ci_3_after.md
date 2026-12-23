**下一步：** 建立 `.github/workflows/test.yml`，貼下面這份，然後 push。

```yaml
name: test
on: [push]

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

**步驟（共 4 步，我還沒改任何檔案）：**

1. 建資料夾 `.github/workflows/`，放入 `test.yml`。
2. 目前這個資料夾不是 git repo，所以要先 `git init`，再連到 GitHub repo（`git remote add origin <網址>`）。
3. `git add . && git commit -m "add CI" && git push`。
4. 到 GitHub repo 的 **Actions** 分頁，看 `test` 是綠勾還是紅叉。

**這份設定怎麼對應你的專案：**
- 測試指令用 README 寫的 `python -m pytest`。
- 專案只有 `cart.py` 和 `test_cart.py`，沒有 `requirements.txt`，所以只裝 `pytest`。之後有其他套件，把 `pip install pytest` 換成 `pip install -r requirements.txt`。
- Python 版本 3.12 是我假設的。你本機用別的版本就改成一樣的。

**可選：**
- 只想在 `main` 跑，並且 PR 也跑：`on: { push: { branches: [main] }, pull_request: }`。
- `on: [push]` 會讓每個 branch 的每次 push 都跑，符合你說的「每次 push」。

**現在做：** 確認你的 Python 版本，在終端機打 `python --version`。

要我直接建檔的話跟我說。
