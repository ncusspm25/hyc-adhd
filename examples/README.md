# How the before / after was measured

Same prompt, same model, same tiny project. "After" has `skills/hyc-adhd` in the project's `.claude/skills/` and the prompt starts with `/hyc-adhd`. "Before" has neither.

| Set | Prompt | Project | Runs each side |
| --- | --- | --- | --- |
| `fix` | test_cart.py 有一個測試沒過，怎麼修？先不要改檔案，告訴我就好。 | `project-zh` | 3 |
| `ci` | 怎麼讓這個專案每次 push 都自動在 GitHub Actions 跑測試？先不要改檔案，告訴我就好。 | `project-zh` | 3 |
| `enfix` | One test in test_cart.py fails. How do I fix it? Do not change any files, just tell me. | `project-zh` | 3 |
| `enci` | How do I make this project run its tests on GitHub Actions on every push? Do not change any files, just tell me. | `project-zh` | 3 |
| `xfix` | same as `enfix` | `project-en` | 3 |
| `xci` | same as `enci` | `project-en` | 3 |
| `learn` | 教我 TCP 三次握手，我完全不懂。 | `project-zh` | 1 |

- Model `claude-sonnet-5-5`, Claude Code 2.1.352, 2026-12-24, `--setting-sources project`, no MCP servers. `fix` and `ci` runs could only read files. `learn` could also write files.
- Every reply is in [`outputs/`](outputs/), unedited except one local file path in `learn_1_after.md`.
- "First line is the action" was judged by the author from the first line of each reply.
- An earlier version of the skill answered English prompts in Chinese. That was found in this test and fixed by the language rule at the top of `SKILL.md`; all six text sets were then rerun with the fixed version. `learn` was run once, before that fix.
- `learn_1_after.html` is exactly what the model wrote. It had no browser tool, so it did not check the page: in level 1 the `seq=x` label overlaps the next arrow's title.

This checks the shape of the replies. It is not a study with readers who have ADHD.

To repeat one run:

```sh
cp -r examples/project-en /tmp/demo && mkdir -p /tmp/demo/.claude/skills
cp -r skills/hyc-adhd /tmp/demo/.claude/skills/ && cd /tmp/demo
echo '/hyc-adhd One test in test_cart.py fails. How do I fix it? Do not change any files, just tell me.' \
  | claude -p --setting-sources project --allowedTools "Read,Glob,Grep"
```

On Windows Git Bash, pass the prompt through stdin as above. As an argument, `/hyc-adhd` is rewritten to a file path and the skill never loads.
