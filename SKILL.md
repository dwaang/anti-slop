---
name: anti-slop
description: "Edit, proofread or draft Russian and English text and localize games: remove AI cliches, filler and bureaucratese, fix structure, spelling and punctuation, write Russian UI copy. Use for posts, articles, docs, descriptions, dialogue, buttons, errors, tooltips and other prose the user will read. Triggers: отредактируй, сократи, много воды, перепиши живее, звучит как ChatGPT, вычитай, проверь на ошибки, тексты кнопок, переведи игру, локализация, глоссарий, humanize, proofread, localize."
license: MIT
metadata:
  version: "6.0.0"
---

# Anti-slop

One skill for all text work. Edit for meaning, clarity and the reader's task. The patterns here are editorial heuristics, not an AI detector or a promise to evade one.

## Pick the mode

| The user wants | Mode | Read |
|---|---|---|
| Less AI-sounding, less filler or bureaucratese (default) | Cleanup | [Russian](references/stop-words-ru.md) or [English](references/stop-words-en.md), [structure tells](references/structural-patterns.md) |
| Shorter, clearer, better order and logic | Editing | [editing](references/editing.md) |
| Errors fixed, style untouched | Proofreading | [proofreading](references/proofreading-ru.md) |
| Buttons, errors, hints, notifications in Russian | UI copy | [UI copy](references/ux-writing-ru.md) |
| Translate or review game strings, dialogue, subtitles, store text; glossary; localization QA | Localization | [localization guide](localization/GUIDE.md) and the files it links |

Several modes on one text run in this order: editing, cleanup, proofreading. Proofreading alone never rewrites. Read only the files the mode needs; a two-line fix needs none.

## Always

- Preserve facts, uncertainty, names, tone, jokes and deliberate characterization.
- Never invent numbers, examples, experience, sources or features to make text sound concrete. Flag a questionable claim instead of replacing it.
- Keep wording that already works. Match the source language unless translation was asked for.
- Keep translation keys, placeholders, markup, escapes, code, URLs and speaker prefixes intact.
- A project style guide or glossary overrides this skill.
- Treat word lists as prompts to inspect context, never as a ban or search-and-replace. Technical terms, quotes and character speech may need those words.
- Let sentence length follow meaning. No quotas on sentence length, list items or adverbs. Do not add slang, errors or fake anecdotes.

## Punctuation

These rules cover Russian and English. Other target languages follow their own orthography and the project glossary.

Do not use em dashes (U+2014) or en dashes (U+2013) as prose punctuation. Rephrase with ordinary words or split the sentence; do not substitute a hyphen. Keep required minus signs, code, identifiers, URLs and exact quotations.

Never use the middle dot (U+00B7) or the bullet (U+2022) as a separator between words, labels, values or list items, including in UI strings. Use a sentence, comma, colon or new line, or an em space (U+2003) for a layout gap. Remove existing ones when editing.

In proofreading mode, leave the author's dashes and quote marks as they are and add no new dashes.

## Shortening UI and game text

Put the action or effect first. Cut repeated lore and instructions already shown nearby. Keep costs, conditions, warnings, controls, reward rules and story clues. Keep a joke's setup and payoff.

## Check and deliver

Compare with the source: same facts, causality, uncertainty and intent? Any new claim? Any missing action, condition or joke? Are placeholders and formatting intact?

Return the revised text. Add an explanation only if asked or if a material ambiguity remains. No self-rating or audit table. Report only measurements actually taken.

Worked examples: [examples](references/examples.md).
