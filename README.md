# clear-ui-copy

A Claude Code skill that stops generated interfaces from explaining themselves and makes every control say what it does.

Without it, generated apps tend to have:
- section footers like "This keeps your data in sync with your account…"
- empty states with a paragraph of advice
- dialogs that restate their title in a sentence
- buttons called `Delete`, `Remove` or `OK` that leave you guessing what is affected

With the skill, the UI has short labels and real data. Buttons use a verb and an object (`Remove from list`, `Delete from this device`, `Delete 3 items (1.2 GB)`), toggles name what is on, and destructive actions say exactly what goes away.

## Install

Copy the folder into your skills directory:

```bash
git clone https://github.com/fvh02/ClaudeAntiErklaerbaer.git ~/.claude/skills/clear-ui-copy
```

Claude Code loads it automatically when it works on UI code. You can also call it with `/clear-ui-copy`.

## Check script

```bash
python3 ~/.claude/skills/clear-ui-copy/scripts/check.py path/to/app
```

The script needs Python 3 and nothing else. It scans Swift, HTML, JS, JSX and TSX files for:
- footers with sentences
- empty-state descriptions
- dialog messages
- long static strings
- hint paragraphs
- long `confirm()` texts
- status emoji (✅ ❌ ⚠️ 🎉)
- vague action labels, in English and German

It exits with code 1 if it finds anything, so you can also use it in CI or a pre-commit hook.
