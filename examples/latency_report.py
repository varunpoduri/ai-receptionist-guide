"""p50 and p95 response gap per stage, from one JSON object per turn.

Usage: python latency_report.py turns.jsonl     (no file: made-up sample data)
Fields, in milliseconds from one clock: speech_end, turn_end, stt_final,
llm_first, tts_first, audio_out. "tool" is true if the turn used a lookup.
"""
import json
import math
import random
import sys

STAGES = [
    ("Turn detection", "speech_end", "turn_end"),
    ("Final transcript", "turn_end", "stt_final"),
    ("Model first token", "stt_final", "llm_first"),
    ("Voice first audio", "llm_first", "tts_first"),
    ("Audio out", "tts_first", "audio_out"),
    ("TOTAL", "speech_end", "audio_out"),
]


def percentile(values, p):
    """Nearest-rank percentile: always a value that really occurred."""
    ordered = sorted(values)
    return ordered[max(0, math.ceil(p / 100 * len(ordered)) - 1)]


def sample(n=400):
    rng = random.Random(7)
    for i in range(n):
        tool = i % 5 == 0
        marks, clock = {"speech_end": 0}, 0
        for (_, _, end), mean in zip(STAGES, (290, 70, 1100 if tool else 330, 130, 45)):
            clock += max(5, int(rng.gauss(mean, mean * 0.25)))
            marks[end] = clock
        yield {"tool": tool, **marks}


def report(turns):
    for label, group in (
        ("Turns without a lookup", [t for t in turns if not t.get("tool")]),
        ("Turns with a lookup", [t for t in turns if t.get("tool")]),
    ):
        if not group:
            continue
        print(f"\n{label} ({len(group)} turns)")
        if len(group) < 200:
            print("  Note: fewer than 200 turns, so treat p95 as a rough guide.")
        print(f"  {'Stage':<20}{'p50 ms':>8}{'p95 ms':>8}")
        for name, start, end in STAGES:
            gaps = [t[end] - t[start] for t in group]
            print(f"  {name:<20}{percentile(gaps, 50):>8}{percentile(gaps, 95):>8}")


if __name__ == "__main__":
    assert percentile(list(range(1, 101)), 95) == 95
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as fh:
            report([json.loads(line) for line in fh if line.strip()])
    else:
        print("No file given: showing made-up sample data.")
        report(list(sample()))
