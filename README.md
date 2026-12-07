# The World Today — 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/dickiyudi/makefun-news-20261206-v2/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/dickiyudi/makefun-news-20261206-v2/reward.svg)](https://make.fun/bounty/news-image-20261206)

## What this is

One picture that sums up the world's news of Sunday, 6 December 2026.
The picture is a front page called *The World Today*: a dusk desert scene
for the lead story, a strip for the big US result, four more stories in a
grid, and a numbers band at the bottom.

## The six stories

1. **Reko Diq siege ends — eight hostages dead.** Pakistani forces storm
   the mine site as the operation closes; all seven gunmen are killed. One
   Australian, two South Africans and five Pakistanis are among the dead.
2. **Democrats win 260 House seats.** A Minnesota recount decided by 317
   votes gives the party its largest House majority since 1990.
3. **Iran seizes a drone boat in Hormuz.** The Revolutionary Guard takes an
   unmanned American vessel in the strait.
4. **Kyiv and Kaniv Dam under fire.** Russian missiles strike the capital
   and a dam; MI6 puts the Russian dead past 600,000.
5. **America loses 6,000 jobs.** November payrolls fall far short of
   forecasts; the jobless rate is 4.0% as the Fed weighs a December hike.
6. **Bolton jailed for six months.** The former adviser is sentenced over
   secret notebooks and fined $2.25m.

The numbers band repeats the three figures that define the day: 8 hostages
dead, 600,000 Russian soldiers dead, 260 Democratic House seats.

## How the picture was made

The picture was drawn fresh for this entry with a small Python script
(Pillow, DejaVu fonts) and saved as a 1024x1024 PNG. The design is a
front page: a charcoal masthead with a gold rule, a painted dusk scene
over the Reko Diq desert for the lead story, a strip for the Democrats'
House win, four stories in a colour-coded grid, and a crimson numbers
band. Every headline and caption was checked to fit its box with no text
cut off.

## How it runs

`main.py` needs nothing but the Python standard library. It checks that
`entry.png` is a real 1024x1024 PNG, then copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy. Nothing is drawn
at grade time, so both runs produce the same file.

## Files

- `main.py` — the entrypoint (pure stdlib copy, with checks)
- `entry.png` — the finished picture, 1024x1024
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
