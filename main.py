import csv
import time
import requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

urls = [
    "https://www.marvel.com/characters/alyssa-moy",
    "https://www.marvel.com/characters/ananastasia"
]
dataset = []

for url in urls:
    try:
        print(f"Page: {url}")
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            print(f"ERROR {response.status_code} for {url}")
            continue

        soup = BeautifulSoup(response.content, "html.parser")

        character = {
            "name": "non-found",
            "link": url,
            "universe": "non-found",
            "other aliases": "non-found",
            "education": "non-found",
            "place of origin": "non-found",
            "identity": "non-found",
            "known relatives": "non-found"
        }

        name_tag = soup.find("span", class_="Masthead__Headline")
        if name_tag:
            character["name"] = name_tag.text.strip()
            print(f"Name: {character['name']}")
        else:
            character["name"] = "name-non-found"

        bio_items = soup.find_all("li", class_="RailExploreBio__Info")
        for item in bio_items:
            title_tag = item.find("p", class_="RailExploreBio__Info__Label")
            value_tag = item.find("ul", class_="RailExploreBio__Info__List")

            if title_tag and value_tag:
                title = title_tag.text.strip().lower()
                value = value_tag.text.strip()

                if "universe" in title:
                    character["universe"] = value
                elif "other aliases" in title:
                    character["other aliases"] = value
                elif "education" in title:
                    character["education"] = value
                elif "place of origin" in title:
                    character["place of origin"] = value
                elif "identity" in title:
                    character["identity"] = value
                elif "known relatives" in title:
                    character["known relatives"] = value

        dataset.append(character)
        time.sleep(1.5)

    except Exception as e:
        print(f"ERROR processing {url}: {e}")

columns = ["name", "link", "universe", "other aliases", "education", "place of origin", "identity", "known relatives"]
output = "marvel_file.csv"

with open(output, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(dataset)

print(f"Done! File: {output} are ready")
