這是一個純 Python 專案，只有 `cart.py` 和 `test_cart.py`，用 pytest 跑測試。我沒有改任何檔案。要讓它每次 push 都在 GitHub Actions 跑測試，照下面做：

**1. 建立 workflow 檔**

路徑要放在 repo 根目錄的 `.github/workflows/test.yml`：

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
      - run: pip install pytest
      - run: python -m pytest
```

- `on: push` 會讓每個分支的每次 push 都觸發。如果也想在 PR 上跑，就保留 `pull_request`。
- 最後一步 `python -m pytest` 就是 README 裡寫的指令。

**2. 把專案放上 GitHub**

這個資料夾目前不是 git repo，所以要先做這幾步：

```
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/<帳號>/<repo>.git
git push -u origin main
```

**3. 查看結果**

push 之後到 GitHub repo 的 **Actions** 分頁，就能看到每次的執行結果。

**補充**
- 專案目前沒有 `requirements.txt`。如果之後加了相依套件，把 `pip install pytest` 換成 `pip install -r requirements.txt pytest`。
- 想同時測多個 Python 版本，可以加 `strategy.matrix.python-version: ["3.10", "3.11", "3.12"]`，再把 `python-version` 改成 `${{ matrix.python-version }}`。
- 想擋住測試失敗的合併，到 repo 的 Settings → Branches 設定 branch protection，把 `test` 設為 required check。

需要的話，我可以幫你把這個 workflow 檔建出來。
