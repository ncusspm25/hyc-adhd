<p align="center">
  <img src="assets/hero.png" alt="hyc-adhd: the same question before and after installing the skill. After, the fix is on the first line." width="100%" />
</p>

<p align="center">
  <strong>Language:</strong>
  <a href="README.md">English</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="skills/hyc-adhd/SKILL.md"><img src="https://img.shields.io/badge/skill-hyc--adhd-E07856?style=flat" alt="Skill hyc-adhd" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT license" /></a>
  <img src="https://img.shields.io/badge/dependencies-zero-2ea44f" alt="Zero dependencies" />
  <img src="https://img.shields.io/badge/-Claude%20Code-D97757" alt="Claude Code" />
  <img src="https://img.shields.io/badge/-Codex-10A37F" alt="Codex" />
</p>

# hyc-adhd

**Install it, then type `/hyc-adhd`.** Replies start with the thing to do. Give it a topic and it builds a visual lesson where you guess first.

It is written for readers with ADHD: small working memory, hard to start, easy to lose the thread. The order changes. The depth stays.

## Before and after

Same prompt, same model, same project. These are real replies.

### 1. "One test fails. How do I fix it?"

<table>
<tr><th width="50%">Before</th><th width="50%">After: <code>/hyc-adhd</code></th></tr>
<tr valign="top">
<td>

`test_free_shipping_at_1000` is the failing test. The bug is in `cart.py`, not in the test.

**Cause:** `total()` checks `if amount > 1000:` at `cart.py:11`. The test order is `[(500, 2)]`, so the subtotal is exactly 1000. That doesn't pass a strict `>`, so shipping stays at 60 and `total` returns 1060 instead of 1000. […]

**Fix:** change line 11 to: `if amount >= 1000:`

[…]

**Unrelated issue:** `coupon_label` isn't covered by a test. It would print `10.0% off` for `0.1`, and floating-point noise can make it uglier for other values […]

</td>
<td>

**Fix:** in `cart.py` line 11, change `>` to `>=`.

`if amount >= 1000:`

**Why:** the failing test is `test_free_shipping_at_1000`. The cart is exactly 1000, and `amount > 1000` is false for 1000. Shipping stays at 60, so `total` returns 1060 instead of 1000. […]

**Next:** make the one-character edit, then run `pytest test_cart.py`.

</td>
</tr>
<tr><td colspan="2">Full replies: <a href="examples/outputs/xfix_1_before.md">before</a> · <a href="examples/outputs/xfix_1_after.md">after</a></td></tr>
</table>

### 2. "Teach me the TCP three-way handshake. I know nothing about it."

<table>
<tr><th width="50%">Before</th><th width="50%">After: <code>/hyc-adhd</code></th></tr>
<tr valign="top">
<td>

84 lines of text: an analogy, an ASCII diagram, a glossary table, four Q&amp;As and a SYN flood note.

You read it from top to bottom.

<a href="examples/outputs/learn_1_before.md">Read the full reply</a> (Chinese)

</td>
<td>

A page with 4 levels. You press **Next** and watch each packet move. Level 2 lets you drop a packet and see the retry.

<img src="assets/learn-after.png" alt="Generated lesson, level 1 of 4: a client and server diagram with SYN and SYN-ACK arrows and step buttons" width="100%" />

<a href="examples/outputs/learn_1_after.html">Get the page</a> · unedited, so it still has a small label overlap

</td>
</tr>
</table>

### What changed, counted

| | Before | After |
| --- | --- | --- |
| First sentence is the fix or the action | 0 of 18 | **18 of 18** |
| Bug-fix replies that add an unrelated issue | 3 of 9 | **0 of 9** |
| Average length, bug fix in English | 669 characters | **433** |
| Average length, CI setup in English | 1,200 characters | **994** |
| Average cost of a text reply | **$0.039** | $0.053 |
| Cost and time of the TCP lesson | **$0.018, 13 s** | $0.165, 64 s |

**What does not improve:** it costs more, because the rules are loaded each time, and a visual lesson takes longer than a text answer. The answers were already correct before.

`claude-sonnet-5-5`, 18 text replies on each side and one lesson. The author judged the first sentences. This checks the shape of replies; it is not a study with ADHD readers. [Method, prompts and all replies](examples/README.md).

## Install

**Claude Code, macOS or Linux**

```sh
git clone https://github.com/ncusspm25/hyc-adhd.git
mkdir -p ~/.claude/skills && cp -r hyc-adhd/skills/hyc-adhd ~/.claude/skills/
```

**Claude Code, Windows PowerShell**

```powershell
git clone https://github.com/ncusspm25/hyc-adhd.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force hyc-adhd\skills\hyc-adhd "$HOME\.claude\skills\"
```

**Codex:** same commands, with `.codex` in place of `.claude`. Call it with `$hyc-adhd`.

Open a new session and type `/hyc-adhd`. To remove it, delete the `hyc-adhd` folder.

## Use

| You type | You get |
| --- | --- |
| `/hyc-adhd` | Action-first replies for the rest of the session |
| `/hyc-adhd TCP handshake` | The same, plus one offline HTML lesson |
| `/hyc-adhd TCP handshake video` | A plan and script for a short level-based video. No renderer is included |
| `stop adhd mode` | Back to normal |

It replies in the language you write in.

## What is inside

- **10 reply rules.** Answer first, numbered steps, one next action, no tangents, at most 5 items in a group. They step aside for safety checks, real ambiguity and full explanations.
- **A lesson recipe.** Stuck situation → rule → you guess → answer → real code or data. One color means one thing.
- **A video recipe.** A 4-second pause after each question. The studies behind it, and what they do not show, are in [`references/video.md`](skills/hyc-adhd/references/video.md).

It is plain Markdown. No hooks, no scripts, no network calls.

## Limits

- It is a writing and teaching style. It is not medical advice, diagnosis or treatment.
- The skill text is in Traditional Chinese, with the language rule in English.
- The model can still miss a rule. The replies in `examples/outputs` show how often in this small test.

## Credits

- Reply rules adapted from [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd), MIT, © 2026 Ayoub Ghriss. License kept in [`LICENSE-i-have-adhd`](skills/hyc-adhd/LICENSE-i-have-adhd).
- The "big pictures, few words" idea comes from [eli5](https://github.com/anthropics/claude-plugins-community/tree/main/eli5) by Thariq Shihipar. The steps here are rewritten.

[MIT](LICENSE)
