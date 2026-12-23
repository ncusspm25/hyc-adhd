**新增一個檔案 `.github/workflows/test.yml`，內容如下，然後 push。** 目前專案沒有 `.github/`，所以是全新建立。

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

**步驟**
1. 建立資料夾 `.github/workflows/`，放入 `test.yml`。
2. 專案還不是 git repo，所以要先 `git init`，再 `git remote add origin <你的 GitHub repo 網址>`。
3. `git add . && git commit -m "add CI" && git push -u origin main`。
4. 到 GitHub repo 的 **Actions** 分頁，看 `test` 有沒有跑，綠勾代表通過。

**這份設定的依據**
- `python -m pytest` 來自 README。
- `pip install pytest` 是因為專案沒有 `requirements.txt`。`cart.py` 和 `test_cart.py` 只 import 自己和 pytest，沒有其他套件。
- Python 3.12 是我挑的，你本機用哪版我沒查。要換就改 `python-version`。

**之後可選**
- `on: [push]` 只在 push 時跑。要連 PR 也跑，改成 `on: [push, pull_request]`。
- 以後有依賴，建 `requirements.txt`，把 `pip install pytest` 換成 `pip install -r requirements.txt pytest`。

**現在可做（2 分鐘內）：** 在 GitHub 上建一個空的 repo，把網址準備好。要我幫你建檔和 init 的話，說一聲。
