"""Seven-Day Desk-Break Plan: write the plan text to /output/entry.txt.

One routine per day, five minutes or less, no equipment, seated at a desk.
Every move is gentle and slow; each day names its moves, holds/reps and
time of day, and ends with the same slow breathing reset.
"""

from pathlib import Path

ENTRY = """Seven-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk. Sit tall, feet flat, move slowly; stop if anything hurts. End each day: breathe 4s in, 6s out x5.
Mon 10:00 Neck & shoulders, 4 min: chin tucks 8x; ear-to-shoulder stretch 20s each side; shoulder rolls 10x back.
Tue 11:00 Eyes, 3 min: look 20ft away 20s x3; slow blinks 10x; close eyes and rest them 20s.
Wed 14:00 Upper back, 5 min: hands behind back, lift chest gently 15s x3; arms overhead 15s x2; shoulder-blade squeezes 10x, 5s each.
Thu 10:30 Hands & wrists, 3 min: wrist circles 10x each way; finger spreads 10x; open-close fists 10x.
Fri 15:00 Lower back & hips, 4 min: gentle seated twist 20s each side; knee lifts 8x each; ankle circles 10x each way.
Sat 09:00 Full reset, 4 min: chin tucks 5x; shoulder rolls 5x; eye rest 20s x2; chest opener 15s x2.
Sun 09:00 Posture check, 4 min: sit tall 1 min; shoulder-blade squeezes 10x, 5s each; ear-to-shoulder stretch 20s each side."""

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
