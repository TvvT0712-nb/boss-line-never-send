#!/usr/bin/env python3.13
"""One line to your boss you'd never send, 200 characters max.

Brief: name the exact moment; specific beats generic, humour,
specificity, relatability. The brief's own examples (2am ping,
final_v7_REAL, nephew promotion, stolen idea) are crowded, so
the pool uses other exact moments: the calendar invite titled
'quick sync' with 14 people, feedback given in a thread the
whole company can see, a deadline moved by emoji. Scored on
concrete prop, quoted boss-speak, and a late turn.
Winner to /output/entry.txt. Stdlib only, deterministic.
"""

import os
import re
from pathlib import Path

_POOL = [
    ("You renamed my file, presented my chart, and thanked "
     "'the team' while looking at me — I have started signing "
     "my work in places only auditors read.", 13),
    ("The 'quick sync' had 14 people, no agenda, and your "
     "holiday photos; my deadline died in that room and you "
     "sent flowers emoji.", 9),
    ("You moved the deadline up with a thumbs-up emoji at "
     "11:47 p.m.; I have moved my resignation into drafts with "
     "the same energy.", 9),
    ("Feedback in the all-company thread was bold; so is "
     "asking me to 'circle back' to the job you gave my "
     "intern yesterday.", 8),
    ("You call me 'family' every Friday and 'headcount' every "
     "budget meeting; pick a surname for me.", 9),
    ("I built the dashboard, you broke the dashboard in the "
     "demo, then asked why it 'felt fragile' — it learned "
     "from management.", 8),
    ("Your 'open door policy' has a calendar link, a waiting "
     "list, and somehow a dress code; the door is a website.", 8),
    ("You approved my holiday, then scheduled the launch "
     "inside it and called it 'great timing for visibility' — "
     "I will be visible from a beach.", 8),
    ("Every idea I bring is 'too early' until you bring it "
     "back in a nicer font; the font is doing a lot of "
     "promoting here.", 7),
    ("You said 'we're all replaceable' in the town hall, then "
     "panicked when my laptop closed; replaceable has a "
     "password, apparently.", 8),
]

CANDIDATES = [line for line, _w in _POOL]
_WIT = dict(_POOL)
_CROWDED = ("final_v7", "nephew", "2am ping", "meeting that could",
            "quick question", "feedback sandwich", "my boss is")
_PROP = ("emoji", "calendar", "dashboard", "thread", "font",
         "laptop", "chart", "agenda", "drafts", "password")


def score(line):
    low = line.lower()
    points = 0
    if re.search(r"\byou\b", low):
        points += 10
    if "'" in line:  # boss-speak, quoted back
        points += 10
    points += min(sum(1 for w in _PROP if w in low), 3) * 5
    if re.search(r"\b\d", line):
        points += 6
    points -= 25 * sum(1 for p in _CROWDED if p in low)
    turn = max(line.rfind(" — "), line.rfind("; "))
    if turn > len(line) * 0.5:
        points += 10
    if 130 <= len(line) <= 200:
        points += 8
    elif len(line) > 200:
        points -= 100
    points += _WIT.get(line, 5) * 3
    return points


def ranked():
    return sorted(CANDIDATES, key=lambda s: (-score(s), len(s), s))


def best_line():
    return ranked()[0]


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main():
    for candidate in CANDIDATES:
        assert len(candidate) <= 200 and "\n" not in candidate
    line = best_line()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
