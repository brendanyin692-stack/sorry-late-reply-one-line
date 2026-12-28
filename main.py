from pathlib import Path

LINE = (
    "Sorry I'm late replying, I read your text at a red light, "
    "said 'oh good point' out loud to my steering wheel, and drove off feeling like a great friend."
)
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="ascii")
print(LINE)
