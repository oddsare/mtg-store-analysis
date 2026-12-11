import requests
import pandas as pd
from datetime import date
from pathlib import Path


def download_file(url,path):
    with session.get(url, stream=True) as response:
        response.raise_for_status()
        with open(path, "wb") as file:
            for chunk in response.iter_content(chunk_size=1024*1024):
                file.write(chunk)
    

session = requests.Session()
session.headers.update({
    "User-Agent" : "MTGExampleApp/1.0",
    "Accept": "application/json;q=0.9,*/*;q=0.8"
})

response = session.get("https://api.scryfall.com/bulk-data")

bulk_data = response.json()

df = pd.DataFrame(bulk_data["data"])
print(df[["name","type","compressed_size","jsonl_download_uri","updated_at"]])

link = df.loc[df["type"] == "default_cards","jsonl_download_uri"].iloc[0]

today = date.today().isoformat()
path = Path(f"data/raw/scryfall_cards_{today}.jsonl.gz")
path.parent.mkdir(parents=True,exist_ok=True)

if path.exists():
    print(f"Already downloaded: {path}")
else:
    download_file(link,path)
    print(f"Saved: {path}")
