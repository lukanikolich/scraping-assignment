from transformers import pipeline
from bs4 import BeautifulSoup
from collections import Counter


model = pipeline(task="token-classification", model="Jean-Baptiste/roberta-large-ner-english", aggregation_strategy="simple")

def find_company_name(html: str) -> str:
    """
    Find and return the most common company name with a legal ending
    like "Inc." or "Ltd." from the HTML content.
    """
    soup = BeautifulSoup(html, "html.parser")

    segments = [
        tag.get_text(" ", strip=True)
        for tag in soup.find_all(string=lambda text: "Inc" in text or "Ltd" in text)
    ]

    org_counter = Counter()

    for segment in segments:
        response = model(segment)
        for entity in response:
            if entity['entity_group'] == 'ORG':
                org_counter[entity['word'].strip()] += 1

    most_common_org = org_counter.most_common(1)
    return most_common_org[0][0] if most_common_org else ""


