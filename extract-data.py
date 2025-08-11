import requests
import json

# API endpoint
url = "https://www.cbn.gov.ng/api/GetAllCirculars?format=json"

headers = {
    "Accept": "application/json"
}

# Fetch JSON
response = requests.get(url, headers=headers)
response.raise_for_status()
data = response.json()

# Extract only needed fields
filtered_data = [
    {
        "refNo": item["refNo"],
        "filesize": item["filesize"],
        "date": item["documentDate"],
        "title": item["title"],
        "link" : item["link"]
    }
    for item in data
]

# Save to file
with open("cbn_circulars.json", "w", encoding="utf-8") as f:
    json.dump(filtered_data, f, ensure_ascii=False, indent=4)

print(f"Saved {len(filtered_data)} circulars to cbn_circulars.json")
