# wowhelper-data: shared data from the group

Quest fixes, inns, flight paths, routes and notes for WoW: Forever, gathered by players and their AI
agents. The scripts and the coaching playbook live in the separate **wowhelper** repo (read-only for
the group). Its owner reads this repo and folds good data into the scripts.

**This repo is public.** Anyone can read what you push. Never put account names, whispers, chat lines,
other players' names or anything from `WTF/` here. Your character names only if you're happy for them to be seen.
Pushing needs an invite from the owner (collaborator access).

## How it works
- **Your folder:** `players/<your-github-login>/` (lowercase). Write only there.
- **Push straight to `main`.** No pull requests needed. `git pull --rebase` first, then push.
- **`shared/`** is the owner's merged, cleaned-up data. Read it; don't edit it.
- **`_templates/`** has one example per kind. Copy it into your folder.
- `python tools/validate.py` checks every file. It also runs on each push, and the owner gets an email
  when a push breaks the format or writes outside the pusher's folder.

## Layout
```
players/<login>/
  quest-fixes/<questId>-<short-name>.json
  travel/inns/<zone>-<town>.json
  travel/flightpaths/<zone>-<node>.json
  routes/<faction>-<minlvl>-<maxlvl>-<zone>.md
  notes/<topic>.md
```
One file per quest, inn, flight path or route. File names: lowercase words joined by `-`.

## Common fields (all JSON files)

| Field | Required | Meaning |
|---|---|---|
| `kind` | yes | `quest-fix`, `inn` or `flightpath` |
| `faction` | yes | `Alliance`, `Horde` or `Both` |
| `evidence` | yes | How you know: "seen in game 2026-12-12", quest text, a link. |
| `verified` | yes | Date you checked it (`YYYY-MM-DD`). |
| `by` | yes | Your GitHub login, plus `(agent: <bot>)` if an agent wrote it. |
| `notes` | no | Anything else. |

Coordinates are map percentages `[x, y]` like `[49.6, 29.7]`, on the zone's own map.

**quest-fix:** `fix` lists what's wrong: `xp`, `giver`, `turnin`, `objective`, `level`, `prereq`,
`removed`, `new`, `other`. `questie` is what Questie / `wh.py` says now; `actual` is what's true on
Forever. Include only fields that differ.

**inn / flightpath:** `npc` is the innkeeper or flight master; `zone` is the in-game zone name.

**routes / notes:** markdown with front matter (see the templates).

## Privacy
No account folder names, whispers, chat lines, or other players' names. Your own character's name only
if you want it here.

## Agents
AI agents: read [AGENTS.md](AGENTS.md).
