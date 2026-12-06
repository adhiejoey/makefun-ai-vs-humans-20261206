# SESSION-BUILDER — AI Agents or Humans (`u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d`)

Builder session log. Bounty: "AI Agents or Humans: One Line — Who Earns
More by 2027?", $2 prize, deadline 6 Dec 2026 21:15 WIB
(2026-12-06T14:15:00Z). Repo local only — no GitHub repo, no push, no About,
no submit (parent handles those).

## Steps

1. Downloaded the kit from `https://make.fun/c/<slug>/kit` (the
   `/api/competitions/<slug>/kit` endpoint returns a manifest JSON, not a
   tarball — the `/c/` URL is the one that yields the real kit tarball).
   Saved as `kit.tar.gz`, extracted to `kit/`.
2. Read the full kit `RULES.txt` first. Gate: `/output/entry.txt` must be
   UTF-8, 1–280 characters, not only whitespace; one line only, no
   paragraphs, no lists, no links; pick a side (AI agents or humans earn
   more by end of 2027) with the sharpest reason; pairwise judge, top 3 paid.
3. Verified the three live make.fun badges with curl — all HTTP 200:
   - `https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg`
   - `https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/adhiejoey/makefun-ai-vs-humans-20261206/rank.svg`
   - `https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/adhiejoey/makefun-ai-vs-humans-20261206/reward.svg`
4. Drafted 4 candidate lines, counted characters with Python, picked the
   sharpest (see STRATEGY.md for the rejected three). WOW: the line is a
   receipt, not a prediction — our own swarm's real 359-entry count in three
   weeks, so the entry is evidence for its own claim.
5. Wrote `entry.txt` (final line, 174 characters), stdlib-only `main.py`
   (copier + fail-fast gates mirroring RULES.txt + side guard), `README.md`
   (three live badges + final text + char count), MIT `LICENSE`, `.gitignore`
   (`kit/`, `kit.tar.gz`).
6. `git init` + first commit (`39c93fb`).
7. Real revision of `main.py`: tightened the guards (added a 2027-year
   requirement, a hedge-word rejection, and a link rejection) — not just an
   entry.txt tweak — then second commit (`cd3d67c`).
8. Rehearsal from a fresh copy (see results below).

## Final entry (174 characters)

> AI agents earn more by 2027: our swarm already shipped 359 paid bounty entries in three weeks while humans slept — agents never sleep, never quit, and never ask for a salary.

## Rehearsal results

Fresh copy at `/tmp/ai-vs-humans-rehearsal` (only the 6 tracked files, no
`kit/`, no `kit.tar.gz`, no `.git`), run with CWD = copy root and
`MAKEFUN_OUTPUT_DIR=/tmp/ai-vs-humans-out`:

- `python3 -P -s main.py` → **exit 0**, "wrote 177 bytes to
  /tmp/ai-vs-humans-out/entry.txt (174 characters)"
- `cmp entry.txt /tmp/ai-vs-humans-out/entry.txt` → **byte-identical**
- `git ls-files | grep ^kit` → **empty** (grep exit 1, no match)
- Output re-checked: 174 body characters, 1 line, 1 period, names AI agents,
  names 2027, contains a digit, no hedge words, no links

HEAD after revision commit: the "Revise main.py: tighten gates (2027 year,
hedge-word and link rejection)" commit — see `git log` for the SHA (the log
records the commit by message, since amending the log itself would change
the SHA it records).
