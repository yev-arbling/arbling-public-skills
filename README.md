# Arbling Agent Skills — Saved AI Buying Answer Checks

Standalone Agent Skills for reviewing **one saved, redacted AI shopping answer or B2B buying brief** using supplied evidence only. No Arbling account, API key, installation script or web access is required. Whatever you share with an assistant is subject to that service’s data policies. Remove personal, confidential and customer information before sharing anything.

## Included skills

### 1. AI Shortlist Check (`skills/ai-shortlist-check/SKILL.md`)

**Question** — Which products did an AI assistant recommend, and could a buyer get the exact version from the seller it linked to?

**Fictional example**

> Buyer — I want a quiet countertop cooler.
>
> Assistant — I would choose Luma Q for its low noise. Nori C is an alternative. Avoid Alto V for this room.

The recommendation came with a separate ad for Vela. The saved dealer page for Luma Q showed no local stock.

| Evidence | Result |
|---|---|
| Luma Q | First choice for noise. Shortlisted (`Luma`). The linked dealer was out of stock in the saved snapshot. |
| Nori C | Second option. Shortlisted (`Nori`). Local availability unknown (no seller snapshot supplied). |
| Alto V | Discouraged — excluded from the shortlist. |
| Vela | Separate sponsored tile — recorded as an advertiser, not a recommendation. |

**Commercial check before changing price** — Check whether another local dealer has the exact Luma Q in stock before offering a discount.

---

### 2. AI Budget Check (`skills/ai-budget-check/SKILL.md`)

**Question** — Did a budget in a saved AI shopping form or B2B brief come from the buyer, a form preset or a later edit?

**Fictional example (B2B)**

> A Toronto firm asks for a payroll review. A saved intake form shows `CAD 5,000` preselected. Later in the thread, the buyer writes: “Up to CAD 3,000 for the initial review.”

| Amount | Source label | Result |
|---|---|---|
| `CAD 5,000` | Visible preset | Form default — does not establish a deliberate buyer budget on its own. |
| `CAD 3,000` | Buyer statement | Supported cap (`up to CAD 3,000`) scoped to the initial review phase only. |

**Commercial check before quoting** — Quote against `CAD 3,000` for the initial review phase only, and ask whether applicable tax (HST) and implementation phases are separate.

---

---

### 3. AI Ad Turn Check (`skills/ai-ad-turn-check/SKILL.md`)

**Question** — When a sponsored card seems to recur in a multi-turn AI shopping thread, does it belong to the follow-up reply, an earlier turn or neither?

**Fictional example**

> Reply 1 recommends Luma and shows “Sponsored by Vela”. Reply 2 recommends Nori. The same Vela tile remains visible above the turn divider while the lower area of Reply 2 is cropped.

| Reply | Explicit recommendation | Sponsored placement | Result |
|---|---|---|---|
| Reply 1 | Luma | Sponsored by Vela | Vela belongs to Reply 1 (visible label tied to Turn 1). |
| Reply 2 | Nori | Unknown (lower area cropped; lingering tile above divider belongs to Reply 1) | No new ad claim for Reply 2 — check the uncropped second reply before changing ad spend. |

## Install or list with the Agent Skills CLI

Review each skill file first:
- [`skills/ai-shortlist-check/SKILL.md`](skills/ai-shortlist-check/SKILL.md)
- [`skills/ai-budget-check/SKILL.md`](skills/ai-budget-check/SKILL.md)
- [`skills/ai-ad-turn-check/SKILL.md`](skills/ai-ad-turn-check/SKILL.md)

With a reviewed local copy of this repository (or from `arbling.com` once published):

```sh
npx skills add . --list
npx skills add . --skill ai-shortlist-check
npx skills add . --skill ai-budget-check
npx skills add . --skill ai-ad-turn-check
```

## Reproduce the shortlist example locally

Python 3.10+ and its standard library are enough. These commands use no network and install nothing.

```sh
python3 tools/check.py < examples/cooler.json
python3 -m unittest discover -s tests
```

The optional tool reads **one manually labelled answer** from standard input, checks annotated recommendations in order, groups repeated brand labels and lists other evidence separately. It cannot classify raw text or verify a live listing. See [`examples/cooler.json`](examples/cooler.json) and [`examples/expected.json`](examples/expected.json).

## Scope

One saved reply supports a narrow finding about that reply. A visible ad does not establish a click or a sale, a preset form value does not establish buyer budget intent, and the absence of a seller snapshot leaves local stock unknown. No AI visibility improvement or sales outcome is promised by running these checks.

For multi-week pre-purchase shortlist and demand-signal reviews across markets and product lines, [Arbling Enterprise](https://arbling.com/enterprise?utm_source=github&utm_medium=referral&utm_campaign=arbling_public_skills) compares measured buyer questions with local offers and commercial records.
