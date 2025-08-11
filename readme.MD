# CBN Circulars Scraper & Google Gemini API Demo

## Overview
This project demonstrates:
1. **Web Scraping** with `requests` and `BeautifulSoup` to collect circulars from the Central Bank of Nigeria's [Circulars page](https://www.cbn.gov.ng/Documents/circulars.html).
2. **File Download & Processing** — Download each PDF, save it locally with a safe filename (no spaces), and store metadata in a JSON file.
3. **Google Gemini API Integration** — Example of sending a text prompt to Gemini and printing the response.

---

## Features
- Scrapes all circulars from the CBN circulars page.
- Saves structured JSON metadata (`cbn_circulars.json`) with:
  - `title`
  - `download_url`
  - `file` (local path to saved PDF)
- Downloads and stores PDFs in a `cbn-data/` folder with filenames converted to hyphen format.
- Demonstrates calling the **Google Gemini API** to answer a simple question.

---

## Requirements
- Python 3.8+
- Install dependencies:
```bash
pip install requests beautifulsoup4 google-generativeai
