# Agent Skills

## First Principles

A skill for revisiting a decision when an assumption could change the answer. It helps you check which steps are necessary, decide what would disprove an option before testing it, and state the assumptions behind any estimate. It can also explain a concept by deriving it from a small example.

### Install

Run this from your project and select your agent when prompted.

```bash
npx skills@latest add lonnrek96/agent-skills --skill first-principles
```

Use a Node.js version supported by the [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill). In Codex, select `$first-principles`. In Claude Code, use `/first-principles`. In a compatible agent, you can also ask in plain language.

> Use first principles to decide whether this workflow needs multiple agents. What would break if we combined the steps, and what test would make us keep them separate?

Use it for a stuck decision, a design with questionable constraints, or a concept you want to understand from the ground up. A routine change with a known solution can follow the usual procedure.

### 繁體中文

從專案目錄執行上方安裝指令，選擇你使用的 agent。適合用在架構、流程、產品或成本決策卡住時，也可以用來理解一個原理。技能會用你提問的語言回覆。

> 用第一性原理幫我判斷這個流程需不需要多個 Agent。合併步驟會影響哪些必要結果？看到什麼測試結果就該保留分工？

[Read the skill / 查看技能原文](skills/first-principles/SKILL.md) · [MIT License](LICENSE)
