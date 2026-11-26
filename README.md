# news-25-b59-numbers — The World in Numbers

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b59-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b59-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A one-page front page for **Wednesday, 25 November 2026**: 50 stories across
10 regions, told through the numbers that define the day.

## The three big numbers

1. **14 partners, 20% China** — Trump hits 14 trading partners with new
   tariffs; China faces a 20% rate.
2. **Kospi −6.16% to 4,697.51** — an AI chip selloff sinks Seoul;
   Samsung −9.87%, SK Hynix −11.05%.
3. **1st foreign astronaut on Tiangong** — Shenzhou-24 carries Pakistan's
   Muhammad Zeeshan Ali to China's space station.

Plus a **BY THE NUMBERS** strip (14 · 20% · −6.16% · 4,697.51 · 9 dead ·
17 trapped in the Bogor gold mine collapse) and a numbered 47-card grid.

Every card carries a letter: **C = confirmed, R = reported, CL = claim**.

## How it is built

- `gen.py` renders `entry.png` (1024×1024) with Pillow at build time.
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` (default `out/`).

## Verification

- `entry.png` is 1024×1024 and under 1 MiB.
- `main.py` verified in a Pillow-free venv: it copies `entry.png`
  byte-identically into `MAKEFUN_OUTPUT_DIR` from a different cwd
  with the repo read-only.
- Date check: Wednesday, 25 November 2026 (25 Nov 2026 is a Wednesday).

## License

MIT — see [LICENSE](LICENSE).
