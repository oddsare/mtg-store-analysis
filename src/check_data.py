from pathlib import Path
import pandas as pd

RAW_DATA = Path(__file__).parent.parent / "data" / "raw"

def latest_file(folder):
    files = sorted(folder.glob("scryfall_*.jsonl.gz"))
    return files[-1]

path = latest_file(RAW_DATA)
print(f"Reading {path}")

cards = pd.read_json(path, lines=True)

print(f"Total cards: {len(cards)}")

first = cards.iloc[0]
print(f"First card: {first['name']} ({first['set']})")
print(f"Prices: {first['prices']}")

usd = cards["prices"].str.get("usd")
no_usd = usd.isna().sum()
print(f"No USD price: {no_usd} ({no_usd / len(cards):.1%})")

