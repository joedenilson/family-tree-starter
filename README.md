# Family tree starter

Research your family tree with an AI assistant, without filling it with other people's mistakes.

This is a jumpstart from someone who has done it: the prompt, the working rules, where to look, and a small
helper program. The rules matter most. Nearly every one is there because of a mistake that took time to undo.

## Pick a way to start

**Easy: any AI chat.** Copy everything in [PROMPT.md](PROMPT.md) into a new chat and answer its questions.
Nothing to install. Good for your first few evenings, and for reading old records you've photographed.

**Full: an AI that works in a folder on your computer.** This is much better once you have more than about
30 people, because the AI can read and update the tree itself.

1. Download this project: green **Code** button, then **Download ZIP**. Unzip it.
2. Install [Claude Code](https://code.claude.com/docs/en/quickstart) (needs a paid plan) and
   [Python](https://www.python.org/downloads/) 3.8 or later. Other coding assistants work too: they read `AGENTS.md`.
3. If you already have a tree on Ancestry, MyHeritage, Findmypast or similar, export it as a **GEDCOM** (`.ged`)
   file and save it in this folder as `my-tree/tree.ged`. If not, the AI will make one.
4. Open Claude Code in this folder and say: **"Read CLAUDE.md and help me get started."**

## Before you search anything

- **Ring your oldest relatives first.** Records will still be there next year. Use
  [the question list](templates/questions-for-relatives.md), and take a photo album with you.
- Photograph the backs of photos, memorial cards, headstones, and the family Bible if there is one.
- Choose one line and go back one generation at a time. Don't start with a famous ancestor and work down.

## What's here

| File | What it's for |
|---|---|
| `PROMPT.md` | The all-in-one prompt for any AI chat |
| `CLAUDE.md` | The rules the AI follows when working in this folder |
| `guides/method.md` | How to tell whether a record is really your person |
| `guides/using-ai-well.md` | Checks and habits from other people using AI for family history, and from us |
| `guides/ireland.md` | Irish records: what's free, and the traps |
| `guides/elsewhere.md` | Britain, New York and the rest of the US |
| `guides/side-avenues.md` | Newspapers, wills, dog licences, court books, land, DNA and other ways round a dead end |
| `guides/small-clues.md` | True examples of one odd line in a record opening up a family |
| `templates/` | Research log, to-do list, questions for relatives |
| `tree.py` | Checks the tree for damage, finds gaps and the weakest links, makes a page to browse and a copy that's safer to share |
| `example/` | A tiny invented tree to try things on |

Try the helper: `python3 tree.py page example/example.ged example.html`, then open `example.html`.
(On Windows, type `py` instead of `python3`.)

## Privacy

- Your tree holds living people's birthdays and mothers' maiden names, which are common security answers.
  **Keep it private.** Never put it in a public GitHub project, including a public copy of this one.
- This project ignores the `my-tree/` folder and all `.ged` files, so git won't pick them up by accident.
  That also means GitHub is not backing them up: keep your own copy somewhere safe.
- Whatever you show an AI is sent to the company that runs it. Check its privacy settings, and ask relatives
  before adding sensitive things about them.
- `tree.py share` leaves out people who may be living, and all private notes. It is a cautious guess, not a
  guarantee, and a `BIO:` note about someone who has died can still mention the living. Read the result before sending it.

## Paying for things

Go as far as you can on free records first. When you do pay, save up your questions, take one month,
work hard, **save every image you rely on**, and turn off auto-renew the day you sign up.

## Licence

[MIT](LICENSE): use it, change it, pass it on.
