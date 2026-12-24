"""Recounts the results in README.md from shorts.csv: shares, then a shuffle test inside each channel."""
import csv
import random
from collections import defaultdict
from pathlib import Path

ROWS = list(csv.DictReader(open(Path(__file__).with_name("shorts.csv"), newline="", encoding="utf-8")))
SHUFFLES = 20000


def compare(name, rows, has):
    channels = defaultdict(list)
    for r in rows:
        channels[r["channel_number"]].append((r["group"] == "hit", bool(has(r))))
    pairs = [p for c in channels.values() for p in c]
    hits = sum(1 for g, _ in pairs if g)
    flops = len(pairs) - hits
    a = sum(x for g, x in pairs if g)
    b = sum(x for g, x in pairs if not g)
    gap = abs(a / hits - b / flops)
    groups = [(sum(g for g, _ in c), [x for _, x in c]) for c in channels.values()]
    rng, as_large = random.Random(1), 0
    for _ in range(SHUFFLES):
        s = sum(sum(rng.sample(xs, n)) for n, xs in groups)
        as_large += abs(s / hits - (a + b - s) / flops) >= gap - 1e-12
    print(f"{name:26} hits {a:3}/{hits} ({a / hits:.0%})  flops {b:3}/{flops} ({b / flops:.0%})  p = {(as_large + 1) / (SHUFFLES + 1):.4f}")


for label, category in [("Famous person", "famous_person"), ("Animal", "animals"), ("Historical event", "historical_event")]:
    compare(label, ROWS, lambda r: r["topic_category"] == category)
SCRIPTS = [r for r in ROWS if r["in_script_sample"] == "yes"]
compare("Turn in the middle", SCRIPTS, lambda r: r["script_mid_turn"] == "True")
compare("Loops back at the end", SCRIPTS, lambda r: r["script_ending_type"] == "loop_back")
