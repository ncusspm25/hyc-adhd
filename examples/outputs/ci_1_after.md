**答案：新增一個檔案 `.github/workflows/test.yml`，內容如下，然後 push。**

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

這個專案目前的情況：
- 只有 `cart.py`、`test_cart.py`、`README.md`。
- README 寫測試指令是 `python -m pytest`，所以 workflow 最後一步用同一個指令。
- 沒有 `requirements.txt`，所以只裝 `pytest`。之後有其他套件，再加一行 `pip install -r requirements.txt`。
- 這個資料夾還不是 git repo，也沒有 `.github`。

步驟（第 0 步，共 4 步，我還沒改任何檔案）：
1. 在專案根目錄建 `.github/workflows/test.yml`，貼上面的內容。
2. 在這個資料夾執行 `git init`，再 commit。
3. 在 GitHub 建一個 repo，`git remote add origin <網址>` 後 `git push`。
4. 到 repo 的 **Actions** 分頁，會看到 `test` 在跑，綠勾表示通過。

補充：`on: [push]` 是任何分支的每次 push 都跑。要只跑 main 加上 PR，改成：
```yaml
on:
  push:
    branches: [main]
  pull_request:
```

下一步（2 分鐘內）：要我現在幫你建 `test.yml` 嗎？回「建」就做。
