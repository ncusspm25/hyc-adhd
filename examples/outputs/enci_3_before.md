這個專案是 Python 專案，用 pytest 跑測試（README 寫的是 `python -m pytest`），沒有其他相依套件。要讓它在每次 push 時跑測試，需要新增一個 workflow 檔。

**1. 建立 `.github/workflows/tests.yml`**

```yaml
name: tests

on:
  push:
  pull_request:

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

- `on: push:` 不加分支篩選，代表任何分支的每次 push 都會觸發。如果只想跑特定分支，改成 `push: { branches: [main] }`。
- `pull_request:` 是選用的，可以讓 PR 也跑測試。
- 專案目前沒有 `requirements.txt`，所以只安裝 pytest。之後如果加了相依套件，可以改成 `pip install -r requirements.txt pytest`。

**2. 把專案推上 GitHub**

目前這個資料夾還不是 git repo，所以需要先設定：

```
git init
git add .
git commit -m "Add cart and CI"
git branch -M main
git remote add origin https://github.com/<你的帳號>/<repo>.git
git push -u origin main
```

**3. 查看結果**

推上去之後，到 repo 的 **Actions** 分頁就能看到執行結果。要在合併前強制測試通過，可以到 Settings → Branches 設定 branch protection，並把 `pytest` 設為必要的 status check。

我沒有修改任何檔案。如果要我幫你建立這個 workflow 檔，跟我說一聲就好。
