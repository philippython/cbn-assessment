import requests
import json
import os

# API endpoint
url = "https://www.cbn.gov.ng/api/GetAllCirculars?format=json"

# Base URL
base_url = "https://www.cbn.gov.ng"

# Folder to store PDFs
folder_name = "cbn-data"
os.makedirs(folder_name, exist_ok=True)

# Fetch JSON data
response = requests.get(url, headers={"Accept": "application/json"})
response.raise_for_status()
data = response.json()

updated_data = []

for item in data:
    ref_no = item["refNo"]
    filesize = item["filesize"]
    date = item["documentDate"]
    title = item["title"]
    pdf_link = item["link"]

    # Handle relative vs absolute links
    if pdf_link.startswith("/"):
        pdf_url = base_url + pdf_link
    else:
        pdf_url = pdf_link

    # Create safe filename (replace spaces with hyphens)
    safe_filename = title.replace(" ", "-").replace("/", "-")
    safe_filename = "".join(c for c in safe_filename if c.isalnum() or c in "-_")
    pdf_path = os.path.join(folder_name, safe_filename + ".pdf")

    pdf_response = requests.get(pdf_url, timeout=30)
    pdf_response.raise_for_status()
    with open(pdf_path, "wb") as f:
        f.write(pdf_response.content)
    print(f"Downloaded: {pdf_path}")
        

# Save updated JSON
with open("cbn_circulars.json", "w", encoding="utf-8") as f:
    json.dump(updated_data, f, ensure_ascii=False, indent=4)

print(f"Saved {len(updated_data)} records to cbn_circulars.json")
