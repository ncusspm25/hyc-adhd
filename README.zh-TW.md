<p align="center">
  <img src="assets/hero.png" alt="hyc-adhd：同一個問題，安裝前後的回答。安裝後，修法在第一行。" width="100%" />
</p>

<p align="center">
  <strong>語言：</strong>
  <a href="README.md">English</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="skills/hyc-adhd/SKILL.md"><img src="https://img.shields.io/badge/skill-hyc--adhd-E07856?style=flat" alt="Skill hyc-adhd" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT 授權" /></a>
  <img src="https://img.shields.io/badge/dependencies-zero-2ea44f" alt="零依賴" />
  <img src="https://img.shields.io/badge/-Claude%20Code-D97757" alt="Claude Code" />
  <img src="https://img.shields.io/badge/-Codex-10A37F" alt="Codex" />
</p>

# hyc-adhd

**裝好後輸入 `/hyc-adhd`。** 回覆的第一行就是該做的事。後面加上主題，它會做一份讓你先猜再看答案的圖解。

為 ADHD 讀者設計：工作記憶小、難開始、容易斷線。改的是順序，深度不變。

## 安裝前後差在哪

同一個問題、同一個模型、同一個專案。下面都是真實回覆。

### 1.「有一個測試沒過，怎麼修？」

<table>
<tr><th width="50%">安裝前</th><th width="50%">安裝後：<code>/hyc-adhd</code></th></tr>
<tr valign="top">
<td>

沒過的是 `test_free_shipping_at_1000`。我沒有實際執行測試，是讀程式碼推斷出來的。

**原因**：`cart.py:11` 的免運判斷寫成 `amount > 1000`。測試的購物車是 500×2，剛好 1000 元。這時條件不成立，運費仍是 60，結果是 1060，不是測試預期的 1000。[…]

**修法**：把 `cart.py:11` 改成 `if amount >= 1000:`

[…]

**順帶一提**：`coupon_label` 用 `discount * 100` 會有浮點誤差，例如 `0.07 * 100` 會變成 `7.000000000000001`。[…]

</td>
<td>

**修法：把 `cart.py:11` 的 `>` 改成 `>=`。**

`if amount >= 1000:`

**原因：**
- 沒過的是 `test_free_shipping_at_1000`。
- 它用 `[(500, 2)]`，小計剛好是 1000。
- docstring 寫「滿 1000 免運」，所以 1000 應該免運。
- 現在的 `amount > 1000` 不含 1000，會多收 60 運費，回傳 1060，不是 1000。

[…]

**下一步（2 分鐘內）：** 改完那一個字元，跑 `pytest test_cart.py`。

</td>
</tr>
<tr><td colspan="2">完整回覆：<a href="examples/outputs/fix_1_before.md">安裝前</a>・<a href="examples/outputs/fix_1_after.md">安裝後</a></td></tr>
</table>

### 2.「教我 TCP 三次握手，我完全不懂。」

<table>
<tr><th width="50%">安裝前</th><th width="50%">安裝後：<code>/hyc-adhd</code></th></tr>
<tr valign="top">
<td>

84 行文字：打電話的比喻、ASCII 圖、名詞表、4 題問答，還有 SYN Flood。

要從頭讀到尾。

<a href="examples/outputs/learn_1_before.md">看完整回覆</a>

</td>
<td>

一個 4 關的網頁。按「下一步」，看封包一個一個走。第 2 關可以弄丟封包，看它怎麼重送。

<img src="assets/learn-after.png" alt="產生的教學頁，第 1 關共 4 關：Client 和 Server 之間的 SYN、SYN-ACK 箭頭與步進按鈕" width="100%" />

<a href="examples/outputs/learn_1_after.html">下載網頁</a>・沒有修改過，所以還有一處小標籤重疊

</td>
</tr>
</table>

### 數出來的差異

| | 安裝前 | 安裝後 |
| --- | --- | --- |
| 第一句就是修法或動作 | 18 次中 0 次 | **18 次中 18 次** |
| 修 bug 時順便講無關的問題 | 9 次中 3 次 | **9 次中 0 次** |
| 修 bug 的平均長度（中文） | 370 字 | **346 字** |
| 設定 CI 的平均長度（中文） | 924 字 | **819 字** |
| 文字回覆的平均花費 | **$0.039** | $0.053 |
| TCP 教學的花費和時間 | **$0.018、13 秒** | $0.165、64 秒 |

**沒有變好的地方：** 花費比較高，因為每次都要載入規則。圖解也比純文字久。安裝前的答案本來就是對的。

模型是 `claude-sonnet-5-5`，文字回覆兩邊各 18 次，教學各 1 次。第一句是不是動作由作者判定。這裡測的是回覆的形狀，不是找 ADHD 讀者做的研究。[測法、題目和全部回覆](examples/README.md)。

## 安裝

**Claude Code，macOS 或 Linux**

```sh
git clone https://github.com/ncusspm25/hyc-adhd.git
mkdir -p ~/.claude/skills && cp -r hyc-adhd/skills/hyc-adhd ~/.claude/skills/
```

**Claude Code，Windows PowerShell**

```powershell
git clone https://github.com/ncusspm25/hyc-adhd.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force hyc-adhd\skills\hyc-adhd "$HOME\.claude\skills\"
```

**Codex**：指令相同，把 `.claude` 換成 `.codex`，用 `$hyc-adhd` 呼叫。

開一個新對話，輸入 `/hyc-adhd`。要移除就刪掉 `hyc-adhd` 資料夾。

## 使用

| 輸入 | 得到 |
| --- | --- |
| `/hyc-adhd` | 這個對話之後的回覆都先講動作 |
| `/hyc-adhd TCP 三次握手` | 同上，再加一份離線可開的 HTML 圖解 |
| `/hyc-adhd TCP 三次握手 影片` | 闖關式短片的規劃和稿。不附算繪程式 |
| `關掉 adhd 模式` | 回到一般回覆 |

你用什麼語言寫，它就用什麼語言回。

## 裡面有什麼

- **10 條回覆規則**：答案先講、步驟編號、只給一個下一步、不離題、一組最多 5 項。遇到安全確認、需求不清楚、需要完整解釋時會讓路。
- **圖解做法**：卡住的情況 → 規則 → 你先猜 → 答案 → 真實的 code 或資料。一種顏色只代表一件事。
- **影片做法**：每題停 4 秒讓你猜。背後的研究，以及研究沒有證明什麼，都寫在 [`references/video.md`](skills/hyc-adhd/references/video.md)。

全部是 Markdown，沒有 hooks、沒有腳本、不連網。

## 限制

- 這是寫作和教學的方式，不是醫療建議、診斷或治療。
- 模型還是可能漏掉規則。`examples/outputs` 看得到這次小測試的實際情況。

## 致謝

- 回覆規則改寫自 [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd)，MIT，© 2026 Ayoub Ghriss。授權文字保留在 [`LICENSE-i-have-adhd`](skills/hyc-adhd/LICENSE-i-have-adhd)。
- 「大圖少字」的概念來自 Thariq Shihipar 的 [eli5](https://github.com/anthropics/claude-plugins-community/tree/main/eli5)，步驟是重新寫的。

[MIT](LICENSE)
