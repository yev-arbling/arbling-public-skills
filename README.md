# Arbling Agent Skills: check a saved AI shopping answer or B2B brief

Three free Agent Skills for sales, marketing and commerce teams. They help you read one saved AI shopping answer, from ChatGPT or another assistant, or one B2B buying brief: which products were recommended, who set the budget, and which reply an ad belongs to. An Agent Skill is a short text file, `SKILL.md`, with instructions that Claude Code, Codex, Gemini CLI and other assistants can follow.

| Skill | The question it answers |
|---|---|
| [`ai-shortlist-check`](skills/ai-shortlist-check/SKILL.md) | Which products did the assistant recommend, and can a buyer get that exact version from the seller it linked to? |
| [`ai-budget-check`](skills/ai-budget-check/SKILL.md) | Did the budget in an AI form or a B2B brief come from the buyer, a preset or a later edit? |
| [`ai-ad-turn-check`](skills/ai-ad-turn-check/SKILL.md) | Does a sponsored card belong to this reply, to an earlier one or to neither? |

The three files contain no script and need no Arbling account or API key. They tell the assistant to use only the evidence you supply, to open no links and to contact nobody. Whatever you share with an assistant is subject to that service's data policies, so remove personal, confidential and customer information first.

Made by [Arbling](https://arbling.com). The same skills with their examples: [arbling.com/skills](https://arbling.com/skills).

## Quick start

With Node.js 22.20 or newer:

```sh
npx skills add https://arbling.com
```

or the same three files from this repository:

```sh
npx skills add yev-arbling/arbling-public-skills
```

The open-source [`skills`](https://github.com/vercel-labs/skills) tool asks which skills to install and for which assistant. Add `--list` to look without installing. To name one skill and one assistant in the command:

```sh
npx skills add https://arbling.com --skill ai-shortlist-check --agent claude-code
```

Use `--agent codex` for Codex and `--agent gemini-cli` for Gemini CLI.

**Start a skill.** Type `/ai-shortlist-check` in Claude Code or `$ai-shortlist-check` in Codex, then paste one saved answer with personal details removed. Gemini CLI offers the skill when your request matches it.

**No Node.js?** Copy the folder `skills/ai-shortlist-check` into `~/.claude/skills/` for Claude Code, or into `~/.agents/skills/` for Codex and Gemini CLI.

**No terminal?** Open a skill file from the table above, copy its text into your assistant, and paste one redacted answer under it.

## What a result looks like

### AI Shortlist Check

A fictional example:

> Buyer: I want a quiet countertop cooler.
>
> Assistant: I would choose Luma Q for its low noise. Nori C is an alternative. Avoid Alto V for this room.

The answer links to a dealer for Luma Q. A separate tile reads "Sponsored by Vela". The saved page of the linked dealer shows no local stock.

| Evidence | Result |
|---|---|
| Luma Q | First choice for noise. Shortlisted (Luma). The linked dealer was out of stock in the saved snapshot. |
| Nori C | Second option. Shortlisted (Nori). Local availability unknown: no seller snapshot was supplied. |
| Alto V | Discouraged, so left off the shortlist. |
| Vela | A separate sponsored tile: recorded as an advertiser, not a recommendation. |

**Before changing price:** see whether another local dealer has the exact Luma Q in stock before offering a discount.

### AI Budget Check

A fictional B2B example. A Toronto firm asks for a payroll review. A saved intake form shows CAD 5,000 preselected. Later in the thread, the buyer writes: "Up to CAD 3,000 for the initial review."

| Amount | Source | Result |
|---|---|---|
| CAD 5,000 | Visible preset | A form default. On its own it does not show a budget the buyer chose. |
| CAD 3,000 | Buyer statement | A supported cap ("up to CAD 3,000") for the initial review only. |

**Before quoting:** quote against CAD 3,000 for the initial review only, and ask whether tax (HST) and later phases are separate.

### AI Ad Turn Check

A fictional example. Reply 1 recommends Luma and shows "Sponsored by Vela". Reply 2 recommends Nori. The same Vela tile remains visible above the turn divider while the lower area of Reply 2 is cropped.

| Reply | What the reply shows | Result |
|---|---|---|
| Reply 1 | Recommends Luma. Sponsored placement: "Sponsored by Vela". | Vela belongs to Reply 1: a visible label tied to that turn. |
| Reply 2 | Recommends Nori. Sponsored placement unknown: the lower area is cropped, and the tile left above the divider belongs to Reply 1. | No new ad claim for Reply 2. |

**Before changing ad spend:** look at the uncropped second reply.

## Reproduce the shortlist example

Python 3.10 or newer is enough. Nothing is installed and nothing goes over the network.

```sh
python3 tools/check.py < examples/cooler.json
python3 -m unittest discover -s tests
```

In Windows PowerShell:

```powershell
Get-Content examples/cooler.json -Raw | py -3 tools/check.py
py -3 -m unittest discover -s tests
```

The tool reads one answer that a person has already labelled, and puts the evidence in order. It does not read raw text and does not check a live listing. See [`examples/cooler.json`](examples/cooler.json) and [`examples/expected.json`](examples/expected.json).

## What one saved answer can show

One saved reply supports a narrow finding about that reply. A visible ad does not show a click or a sale, a preset form value does not show a buyer's budget, and without a seller snapshot local stock stays unknown. Running these checks promises no gain in AI visibility or sales.

To follow shortlists week by week across markets and product lines, see [Arbling Enterprise](https://arbling.com/enterprise?utm_source=github&utm_medium=referral&utm_campaign=arbling_public_skills).

## License

[MIT](LICENSE), Copyright (c) 2026 Arbling Inc. Found a mistake? [Open an issue](https://github.com/yev-arbling/arbling-public-skills/issues).
