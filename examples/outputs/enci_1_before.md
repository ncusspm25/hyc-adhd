這個專案是純 Python,用 pytest 跑測試,沒有 `requirements.txt`。要在每次 push 時跑測試,需要三個步驟。

**1. 建立 workflow 檔案**

新增 `.github/workflows/test.yml`:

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

- `on: [push]` 會讓所有分支的每次 push 都觸發。如果也想在 PR 時跑,改成 `on: [push, pull_request]`。
- `python -m pytest` 和 README 的指令相同。
- 專案目前只有 pytest 一個依賴,所以直接 `pip install pytest`。之後依賴變多,可以加 `requirements.txt`,再把這行換成 `pip install -r requirements.txt`。

**2. 把專案推上 GitHub**

目前這個資料夾還不是 git repo。你需要執行 `git init`,commit 後建立 GitHub repo,再 `git remote add origin ...` 並 push。`.github/workflows/` 必須在 repo 根目錄。

**3. 查看結果**

push 之後到 repo 的 **Actions** 分頁,就能看到每次執行的紀錄。想在測試沒過時禁止合併,可以到 Settings → Branches 設定 branch protection,並把這個 job 設為必要檢查。

需要的話,我可以幫你建立這個檔案,也可以幫你做 `git init`。
