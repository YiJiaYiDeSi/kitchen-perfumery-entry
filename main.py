import os

ENTRY = """Santal 33-inspired, kitchen scale edition (20g concentrate)

Top: cardamom CO2 1.2g, violet leaf absolute 0.4g, iris butter 0.8g
Heart: Australian sandalwood oil 5.6g, papyrus oil 1.6g, cedarwood Virginia 2.0g
Base: leather accord 2.4g, ambroxan 3.2g, Iso E Super 2.8g
Total concentrate: 20.0g

Blend in glass, rest 48h. For 100ml at 20%: 20g concentrate + 80g perfumer's alcohol (weigh it, don't eyeball). Macerate sealed and dark for 3-4 weeks, shake weekly, then chill-filter if cloudy.
Wear: start with 2 sprays max, it projects. Patch test on inner elbow for 24h first; keep off broken skin and eyes, away from flame. Not for children or pregnancy without advice. Inspired-by only, not affiliated.
"""

assert len(ENTRY) <= 1000, len(ENTRY)
print(ENTRY, end="")
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except Exception:
    pass
