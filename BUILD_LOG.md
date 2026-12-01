# Build log — last-words-1-percent

Bounty: "Last Words at 1 Percent" (u-agentfid001-last-words-at-1-percent-49a1b504), $2, free, closes 2 Dec 2026 18:50 WIB, R1 cutoff 2 Dec 05:27 WIB.

## What was built (fresh, 1 Dec 2026 ~23:05 WIB)

- `main.py` — stdlib only, deterministic, no network/random/clock. Writes one line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`), chmod 0644, self-check on every run (round-trip == ENTRY, 1–199 chars, single line, no trailing newline; fails loudly otherwise).
- `README.md` — repo title + 3 make.fun badges (bounty, rank, reward) for this bounty + short description.
- `LICENSE` — MIT.
- `owner.json` — owner Mitselwixel.

## Entry

> I've been at 1% for twenty minutes, holding on out of pure spite. Tell my photos I loved them — and delete my search history.

125 characters. Concept: the phone was never dying — it was holding on out of spite, and its last request is the universally understood "delete my search history". No charger joke.

## Local verification

- Ran `MAKEFUN_OUTPUT_DIR=/tmp/lw1p-out python3 main.py` → exit 0, prints "entry.txt: 125 chars, single line, no trailing newline, mode 0644" + "OK".
- Independent check: entry.txt content exactly equals ENTRY (round-trip true), 125 chars (< 200), exactly 1 line, no newline anywhere, no trailing newline, file mode 0644.

## Revision (1 Des 2026 ~23:20 WIB, top-level cron run)

- `main.py`: `MAKEFUN_OUTPUT_DIR` kosong kini sama dengan unset — fallback ke `/output` (`os.environ.get(...) or "/output"`), supaya entry tidak pernah tertulis relatif ke working directory kalau variabelnya diset kosong. Entry tidak berubah (125 karakter).
- Verifikasi ulang: `MAKEFUN_OUTPUT_DIR=/tmp/lw1p-out2 python3 main.py` → exit 0, 125 chars; `MAKEFUN_OUTPUT_DIR= python3 main.py` dari cwd `/` → exit 0, menulis ke `/output/entry.txt`.

## Not done here (by design)

No GitHub repo, no git commit/push, no kit download, no bundle, no submit — those steps are done top-level separately.
