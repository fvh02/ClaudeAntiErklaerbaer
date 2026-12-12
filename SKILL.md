---
name: clear-ui-copy
description: Keeps app interfaces free of explanatory filler text and makes every button, toggle and checkbox say exactly what it does. Use whenever you build or change UI, including screens, settings, lists, empty states, dialogs, alerts, toasts and error messages, in SwiftUI, UIKit, HTML/JS, React or similar. Run the bundled check script before you finish.
---

# Clear UI copy

Generated interfaces tend to explain themselves. Settings sections end in footers like "This keeps your data in sync with…". Empty states carry a paragraph. Every dialog repeats in a sentence what its title already said. Users read this as filler, and it hides the one thing that matters: what each control does.

The goal is an interface that needs no explanation. The labels carry the meaning, and the data speaks for itself.

## 1. No explanatory text

**Allowed**
- **Labels:** titles, section headers, button and toggle labels. Short, sentence case, no trailing period.
- **Data:** numbers, sizes, dates, counts and states, for example `12 items · 3.4 GB free` or `Last checked 14:05`.
- **Status and errors:** at most 4–5 words, with no reason and no advice, for example `Server unreachable` or `Video won't start`.
- **Steps:** only when the user must do something outside the app. Use a short numbered list of commands with no prose around it.

**Not allowed**
- Section footers that describe behaviour. A footer may hold data only.
- Empty states with a description paragraph. Use a title, a symbol and at most one action.
- Alert or confirmation messages that restate the title or explain consequences in prose. Let the title and the button labels do it (see section 2).
- Sentences about how something works, why, what happens in the background, where data is stored, platform limitations, or "you can also…".
- Info banners and hint paragraphs (`<p class="hint">`, muted helper text under fields).
- Long `confirm()` texts.
- Emoji as status (✅ ❌ ⚠️ 🎉).

If something really needs explaining, say it once in your reply to the person you are building for, not in the UI.

## 2. Controls say what happens

A control's label is the only explanation it gets, so it has to carry the consequence.

- **Verb plus object.** Write `Delete card`, `Remove from list`, `Install`, `Stop sharing` and `Scan for viruses`, not `Delete`, `Remove`, `Load`, `End` or `Check`. A bare verb is fine only when the object is unmistakable from the row or screen it sits in, as in a swipe action on a single row.
- **Say the scope when it differs from what people expect.** Use `Remove from list` when the file stays, `Delete from this device` when the server copy stays, and `Move to trash` when the delete is reversible.
- **Destructive actions** use the platform's destructive role or colour and name exactly what is destroyed. In confirmation dialogs the confirming button repeats the action (`Delete scan`), never `OK` or `Yes`.
- **Counts on bulk actions:** `Delete 3 items (1.2 GB)`. The label updates with the selection and the button is disabled when nothing is selected.
- **Toggles and checkboxes** name the thing that is on when they are on: `Notify about new offers` or `Download on Wi-Fi only`. Avoid negations (`Don't…`) and vague nouns (`Sync`, `Mode`).
- **Choices between alternatives** name each outcome, for example `Disconnect, keep items` and `Disconnect, clear list`.
- **Icon-only buttons** only for universal icons (close, back, add, settings, share). Everything else gets a visible text label. Every icon button has an accessibility label.
- **Never use `OK`, `Yes`, `No`, `Submit` or `Continue`** for an action that changes something. `OK` is only for acknowledging a message.
- **Show state in the control.** Use a disabled state while work is running, a spinner inside the button, and a changed label after success (`Installed`), instead of a sentence somewhere else.

## Check before finishing

```bash
python3 <skill-folder>/scripts/check.py <source-folder> [...]
```

The script flags footers with sentences, empty-state descriptions, dialog messages, long static strings, hint paragraphs, long `confirm()` texts, status emoji and vague action labels in Swift, HTML, JS, JSX and TSX. It understands English and German labels. Fix every hit, or confirm that it is data. The work is done when the script reports nothing.
