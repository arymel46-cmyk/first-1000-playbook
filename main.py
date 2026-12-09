#!/usr/bin/env python3
"""The First $1,000 Playbook - writes a one-week plan (<=900 chars) to /output/entry.txt."""
import os
import sys

PLAN = (
    "Day 1: pick one niche - dental clinics nearby. Build a demo AI receptionist on Vapi's "
    "free tier wired into Cal.com: it picks up missed calls, books them in and texts "
    "a confirmation. Cost: $20 of Claude. Day 2: film a 90-second Loom of the demo taking a "
    "missed call. Days 3-4: your agent pulls 40 clinics off Google Maps and writes each "
    "a short personal email - 'you missed calls last Tuesday, hear an AI answer one' - send "
    "all 40; expect 4-6 replies and 2 live demos. Day 5: run the demo live on the owner's own "
    "phone and close one clinic at $1,000 setup, half the $3,500 market rate, plus $200 a month "
    "care, paid by card through a Stripe link. Days 6-7: install it, test 20 calls, hand over. "
    "Math: $1,000 - $20 tools - $30 Stripe fee (3%) = $950 net in week one. No replies by day 4? "
    "Aim the same demo at HVAC firms and resend the same emails. Start today: build the demo, then ring it yourself."
)


def _check(text):
    assert 1 <= len(text) <= 900, f"plan is {len(text)} chars, gate is 1-900"
    assert text == text.strip() and "\n" not in text


def main():
    text = PLAN.strip()
    _check(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
