# Schemathesis exercises repo

Can be used as part of larger training or workshop.

Made for my own use. Provided as is. Expect no maintenance except when I need it for my purposes.

## Requirements

- [uv](https://docs.astral.sh/uv/)
- A terminal. VS Code's integrated terminal is assumed in the instructions, but any
  terminal works - the commands are identical.

## Install

Run once, from the repo root:

```shell
uv sync
```

The **repo root** is the folder that contains this `README.md` and `pyproject.toml`.

## Repository layout

- `demo/` - demo used during the training.
- `exercises/01-align-both-ways/` - exercise 1.
- `exercises/02-green-not-correct/` - exercise 2.

## Working with terminals

This training uses one word - **terminal** - for everything: VS Code's integrated
terminal, Windows Terminal, PowerShell, Bash. It is also what other documentation
may call a _shell_, a _command line_, or a _CLI_.

Every command block belongs to the folder named directly above it. Paths such as
`exercises/01-align-both-ways` are relative to the repo root. To get a terminal
into an exercise folder, do one of these:

- From the repo root, run `cd exercises/01-align-both-ways`.
- In VS Code, right-click the folder in the Explorer and choose
  `Open in Integrated Terminal`.

### Opening terminals

A terminal stays in the folder where it was opened. Opening a new terminal starts
in the repo root, even if the previous terminal had `cd`-ed somewhere else.

| What you want            | How                                                                     |
| ------------------------ | ----------------------------------------------------------------------- |
| A new terminal           | `Terminal > New Terminal` (`` Ctrl+Shift+` ``). Starts at repo root.    |
| A terminal in one folder | Right-click the folder in the Explorer > `Open in Integrated Terminal`. |
| Move a terminal          | `cd exercises/01-align-both-ways` from the repo root.                   |
| See where you are        | The terminal prompt, or `pwd` (Bash) / `Get-Location` (PowerShell).     |
| Stop a running server    | `Ctrl+C` in that terminal.                                              |
| Close a terminal         | The trash icon on the terminal tab.                                     |

### Telling terminals apart

The exercises need two terminals at the same time: one for the API, one for
Schemathesis. Rename each tab so you can tell them apart:

- Right-click the terminal tab > `Rename`, or
- Open the Command Palette (`Ctrl+Shift+P`) and run `Terminal: Rename`.

Give them names like `api` and `schemathesis`.

If a command fails because it cannot find a file (for example `app.py`), you are
most likely in the wrong folder. Compare the path in the error with the folder
named above the command block.
