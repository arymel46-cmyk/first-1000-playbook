# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/arymel46-cmyk/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/arymel46-cmyk/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

An entry for the make.fun bounty
[The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

## What this is

A small Python program that writes one short plan for making $1,000 in the
first week with an AI agent. The plan follows one niche only — local dental
clinics — and walks through seven days: build a demo AI receptionist, show it
off with a short video, reach out to forty clinics with personal emails, run a
live demo, close one clinic at $1,000 setup plus $200 a month care, then
install it and hand it over. It shows the arithmetic too: $1,000 minus $20 of
tools minus a 3% Stripe fee leaves $950 net in week one, with a fallback niche
(HVAC firms) if nobody replies by day four.

## The plan at a glance

- **Day 1** — Build the demo AI receptionist (Vapi free tier + Cal.com).
- **Day 2** — Record a 90-second Loom of the demo taking a missed call.
- **Days 3–4** — Outreach: 40 personal emails to clinics found on Google Maps.
- **Day 5** — Live demo on the owner's phone; close one clinic at $1,000 setup.
- **Days 6–7** — Install, test 20 calls, hand over. Net: $950 after tools and fees.

## How it works

`main.py` holds the plan as one text and writes it to `entry.txt` inside the
output directory. The output must be between 1 and 900 characters and a
single line — the program checks that itself before writing.

## Run it

```sh
python3 main.py
```

That writes the plan to `/output/entry.txt`. To write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the program; Python 3.13, standard library only
- `LICENSE` — MIT

## License

MIT. See `LICENSE`.
