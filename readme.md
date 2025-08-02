# Assignment 1

This tool automatically visits a list of websites and extracts:

- **Company name** (e.g., `Webflow, Inc.`)
- **Company logo** (image URL or inline SVG saved as a file)

It uses a headless browser (Playwright + stealth) to load each site and mimic human behavior, helping bypass bot protection. It then applies a Named Entity Recognition (NER) model to detect company names and parses HTML to locate likely logo images.

Results are saved in a `result.csv`.

## Setup
- `python3.11 -m venv venv` (version 3.11 needs to be used since PyTorch doesnt support newer versions)
- `source venv/bin/activate`
- `pip install -r requirements.txt`
- `python -m playwright install --with-deps chromium`
- `huggingface-cli login` (paste token)
- `python -m pip install --upgrade torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu`
- run app with: `python main.py`

# Assignment 2

Described in assignment_2.txt