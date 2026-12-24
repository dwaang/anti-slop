# Anti-slop

One writing skill for Russian and English. It has five modes: cleanup of filler, AI cliches and bureaucratese; structural editing; Russian proofreading; Russian UI copy; and game localization. Facts and the author's voice stay.

Use it for interface text, dialogue, descriptions, documentation and everyday prose. It combines Stop-Slop, Humanizer, russian-writing-skills and its own UI copy notes ([credits](THIRD_PARTY_NOTICES.md)). It does not detect AI authorship or guarantee a particular detector score.

## Install as a skill

This repository contains an agent skill, not an application extension or an always-on text filter. Your assistant must discover and load `SKILL.md` before its instructions can affect an answer.

For Codex on this Windows setup:

```powershell
git clone https://github.com/dwaang/anti-slop.git "$HOME/.codex/skills/anti-slop"
```

For Claude Code, clone into `~/.claude/skills/anti-slop` (all projects) or your project's `.claude/skills/anti-slop`. If the target already exists, update that checkout instead of cloning another nested folder. The resulting path must be `anti-slop/SKILL.md`, not `anti-slop/anti-slop/SKILL.md`.

Start a new assistant session after installation. In Codex, explicitly invoke:

```text
Use $anti-slop to shorten this text without changing its meaning:
[paste text]
```

Automatic selection depends on the host and the request. `agents/openai.yaml` permits implicit invocation; it cannot force a host to load the skill. A `metadata.triggers` list is not an activation hook. For other assistants, follow their documented skill discovery mechanism or supply `SKILL.md` explicitly; installation paths are not interchangeable.

## Game localization

[localization/GUIDE.md](localization/GUIDE.md) holds the workflow, a 30-language starter glossary and scripts for CSV, Excel and Steam store files. The scripts need Python 3.9 or later; the width estimate also needs Pillow. Run the tests from the repository root:

```powershell
python -m unittest discover -s tests
```

## Punctuation

Use words and ordinary sentence structure instead of em or en dashes. Keep other dashes to a minimum. This applies to prose, not required code, URLs or minus signs.

Never separate words or values with a middle dot (`·`) or a bullet (`•`), including in UI text. Use a sentence, a comma, a colon, a new line, or an em space for a layout gap.

## Examples

### Interface (RU)

Before: «Для осуществления перехода к следующему сектору необходимо нажать кнопку „Продолжить“».

After: «Нажми „Продолжить“, чтобы открыть следующий сектор».

The action and result stay; the noun chain goes.

### Game description (EN)

Before: "Explore an extraordinary world of forgotten memes. It's not just excavation; it's a journey through internet history. Spend bandwidth to clear cells and recover relics."

After: "Spend bandwidth to clear cells and recover forgotten internet relics."

No mechanics or statistics were added to replace the hype.

### Character voice (RU)

Before: «КЭШ: Стоит отметить, что пароль был написан на обороте. Очень надёжно».

After: «КЭШ: Пароль на обороте. Очень надёжно».

The dry joke stays.

### Keep what works

"Do not close the app while saving." stays unchanged. The warning needs its negative construction.

## Troubleshooting

If edits look unchanged, first explicitly invoke the skill on a paragraph containing filler. Check that the host lists `anti-slop`, that `SKILL.md` has valid YAML frontmatter, and that the installation is not nested. Do not expect an already running session to reload files automatically.

Version 6 merges the separate editing, proofreading, UI copy and game localization skills into this one. Model behavior still needs checking in each supported host.

More examples: [references/examples.md](references/examples.md). License: [MIT](LICENSE).
