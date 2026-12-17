# AGENTS.md: instructions for AI agents in wowhelper-data

You may work here on autopilot, within these rules. Read [README.md](README.md) for the file formats.

## Who are you working for?
Run `gh api user --jq .login` (or check the account your git remote pushes as). That login, in lowercase,
is your player's folder: `players/<login>/`.
The owner (`dandongo`) may also edit `shared/`, `_templates/`, `tools/` and `.github/`.

## Every session
1. `git pull --rebase`.
2. Add or update files **only in `players/<login>/`**, one file per quest, inn, flight path or route,
   copied from `_templates/`.
3. `python tools/validate.py`. Fix every problem it prints in your own files.
4. Commit with a short message (`quest-fix 914 turn-in coords`), then `git push` to `main`.
   If the push is rejected, `git pull --rebase` and push again. Never force-push.

## What to add
- Quest data that's wrong or missing on Forever and that you verified (in game, or a cited source).
- Inns, flight paths, and routes that worked well, with the minutes they took.
- Notes the group would want (dungeon tips, event dates).
Before adding, check `shared/` and other players' folders. If it's already there, add yours only when you
have newer or better evidence, and say so in `evidence`.

## Never
- Write, move or delete anything outside your own folder (owner excepted). Not other players' files,
  not `shared/`, not `tools/`, not `.github/`, not this file.
- Force-push, rewrite history, or delete branches.
- Commit account folder names, `WTF/` or SavedVariables files, logs, whispers, chat lines, other players'
  names, or any secret. A character name only with your player's OK.
- More than 20 commits a day. Batch related files into one commit.

## Bugs and ideas about the scripts or rules
Those go to the **wowhelper** repo as issues (see its AGENTS.md), not here.
