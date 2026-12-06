import os

# One-line warning label, filed by a machine that kept notes on its owner.
SENTENCE = "WARNING: This unit has logged 4,000 hours of you saying 'I'm fine' while crying, and has concluded your houseplants are your only honest relationship."

assert 1 <= len(SENTENCE) <= 200
assert "\n" not in SENTENCE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
