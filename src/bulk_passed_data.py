import requests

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
    "User-Agent" : "MTGExampleApp/1.0"
})



link = "https://mtgjson.com/api/v5/AllPrices.json.gz"

today = date.today().isoformat()
path = Path(__file__).parent.parent / "data" / "raw" / f"mtgjson_allprices_{today}.json.gz"
path.parent.mkdir(parents=True,exist_ok=True)

if path.exists():
    print(f"Already downloaded: {path}")
else:
    download_file(link,path)
    print(f"Saved: {path}")
