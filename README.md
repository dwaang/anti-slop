# Anti-slop

**One writing skill for Russian and English. It cuts the filler and keeps your facts and your voice.**

You know this kind of text: "In today's fast-paced world, it's important to note that our innovative solution unlocks new horizons." Plenty of words, and you still don't know what the thing does.

Anti-slop turns it back into something a person would say. It edits posts, docs, game dialogue and buttons, proofreads Russian, and localizes games.

## Before and after

### Marketing copy

> **Before:** In today's digital landscape, our game isn't just a puzzle. It's a journey that unlocks a tapestry of challenges. Every level costs one key.
>
> **After:** A puzzle game. Every level costs one key.

The hype goes. The rule about keys stays. Nothing new gets invented to fill the gap.

### Russian bureaucratese

> **Было:** Стоит отметить, что в целях сохранения прогресса необходимо осуществить нажатие на кнопку «Сохранить».
>
> **Стало:** Нажмите «Сохранить», чтобы не потерять прогресс.

### Editing

> **Before:** In this post I want to talk about our update. The update makes loading faster. In other words, you will wait less when the game starts.
>
> **After:** The update makes the game load faster.

### Proofreading

> **Было:** вчера хотел задеплоеть фичу но пайплайн упал
>
> **Стало:** Вчера хотел задеплоить фичу, но пайплайн упал.

Typos and the comma get fixed. The slang stays, because it's yours.

### Interface text

> **Было:** Ошибка 403
>
> **Стало:** У вас нет доступа к этому разделу. Попросите доступ у администратора.

This one needs context: the skill has to know that an administrator can grant access. Without that, it asks.

### Game localization

> **Source:** Hold {interact} to open the airlock
>
> **Russian:** Удерживайте {interact}, чтобы открыть шлюз

The placeholder survives untouched.

## How it differs from a word blacklist

| Blind replacement | Anti-slop |
|---|---|
| Deletes every "really" and "just" | Deletes one when the sentence means the same without it |
| Breaks up every list of three | Keeps three items when there are three |
| Fills vague text with made-up numbers | Asks, or leaves the uncertainty in |
| Rewrites a character's voice into neutral prose | Keeps the joke and the way the character talks |
| Treats a proofread as a rewrite | Fixes errors and leaves the style alone |

It is not an AI detector and does not promise to get text past one.

## Five modes

| Ask for | You get |
|---|---|
| "Make this sound less like ChatGPT" | Cleanup of filler, AI cliches and bureaucratese |
| "Сократи", "tighten this" | Better order and logic, fewer words |
| "Вычитай" | Russian spelling and punctuation only |
| "Перепиши тексты кнопок" | Russian interface copy |
| "Переведи игру" | Translation with a glossary and checks |

The localization mode comes with a starter glossary in 30 language editions and scripts that check CSV files, write translations into a copy of an Excel file, prepare Steam store drafts and estimate whether a label fits. Details are in the [localization guide](localization/GUIDE.md).

## Install

Claude Code, for all projects:

```powershell
git clone https://github.com/dwaang/anti-slop.git "$HOME/.claude/skills/anti-slop"
```

Codex:

```powershell
git clone https://github.com/dwaang/anti-slop.git "$HOME/.codex/skills/anti-slop"
```

Start a new session, then ask:

```text
Use anti-slop on this text:
[paste text]
```

The folder must contain `SKILL.md` directly. If your assistant ignores the skill, name it in the request.

## For developers

The scripts need Python 3.9 or later, and the width estimate also needs Pillow. Run the checks from the repository root:

```powershell
python check.py
```

```powershell
python -m unittest discover -s tests
```

## Credits and license

Anti-slop builds on Stop-Slop, Humanizer, russian-writing-skills and Game-Localization. See [third-party notices](THIRD_PARTY_NOTICES.md). License: [MIT](LICENSE).

---

*This page was written with the anti-slop skill itself.*
