# Skills

Install these [Agent Skills](https://agentskills.io/) individually.

| Skill | What it does | skills.sh |
| --- | --- | --- |
| [first-principles](skills/first-principles/SKILL.md) | Revisit a decision, check which steps are necessary, or explain a concept from its fundamentals. | [View on skills.sh](https://www.skills.sh/lonnrek96/skill/first-principles) |
| [obsidian-vault-health](skills/obsidian-vault-health/SKILL.md) | Audit a selected Obsidian vault for broken links, missing anchors, and malformed frontmatter without editing notes. | [View on skills.sh](https://www.skills.sh/lonnrek96/skill/obsidian-vault-health) |
| [mac-storage-cleanup](skills/mac-storage-cleanup/SKILL.md) | Audit Mac storage, recommend what to clear, and measure the space recovered after an approved cleanup. | — |

## Install

Run the command for the skill you want from your project directory and choose your agent when prompted.

```bash
npx skills@latest add lonnrek96/skill --skill first-principles
npx skills@latest add lonnrek96/skill --skill obsidian-vault-health
npx skills@latest add lonnrek96/skill --skill mac-storage-cleanup
```

Use a Node.js version supported by the [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill). Select the installed skill with `$skill-name` in Codex or `/skill-name` in Claude Code.

## First Principles

Use it when an assumption could change a decision or when you want to understand how something works. It helps identify necessary steps, define what would disprove an option before testing, and state the assumptions behind an estimate. It can also derive a concept through a small example.

> Use first principles to decide whether this workflow needs multiple agents. What would break if we combined the steps, and what test would make us keep them separate?

## Obsidian Vault Health

The checker needs Python 3.9 or newer and PyYAML. Give it the vault directory you want checked. If PyYAML is missing, install it from the skill's [requirements.txt](skills/obsidian-vault-health/requirements.txt) in an isolated Python environment outside the vault. The checker runs locally and does not rewrite notes.

> Audit my selected vault. Start with issue counts and focus on broken links and missing headings.

Reports can contain private filenames and link targets. Use `--summary-only` for counts or review redacted output before sharing it. See the [reporting guide](skills/obsidian-vault-health/references/reporting.md) and the [full setup and examples](README.obsidian-vault-health.md) ([繁體中文](README.obsidian-vault-health.zh-TW.md)).

## Mac Storage Cleanup

Use on macOS to identify reclaimable space in browser caches, development tools, old app files, Docker, Android Emulator, and Playwright. It audits local files and reports what each cleanup would affect. It removes files only when you select the items to clean.

> Check what's taking up space on my Mac and suggest what I can clear. Leave my photos, project worktrees, and Docker volumes alone.

## 繁體中文

從專案目錄執行對應的安裝指令，就能單獨裝任一項技能。

- **第一性原理**適合在架構、流程、產品或成本決策卡住時使用，也能從基本概念解釋一個原理。
- **Obsidian 筆記庫健康檢查**會檢查指定筆記庫的壞連結、找不到的標題或區塊，以及 YAML 前置資料錯誤。需要 Python 3.9 以上及 PyYAML。想先保護筆記名稱和連結，可先請它只回報問題數量。
- **Mac 磁碟清理**會先量測並列出可清項目、占用空間和清除後的影響。你指定要清的項目後才執行，並回報實際騰出的空間。可先交代要保留的資料夾。

## License

These skills use the MIT License. See the [collection license](LICENSE) and the original [Obsidian Vault Health copyright notice and license](skills/obsidian-vault-health/LICENSE).
