from fetch import fetch_html
from name_finder import find_company_name
from logo_finder import find_company_logo
import csv

urls = ["https://webflow.com", "https://www.11x.ai", "https://scale.com"]

with open('result.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['url', 'name', 'logo'])

    for url in urls:
        html = fetch_html(url)
        company_name = find_company_name(html)
        company_logo = find_company_logo(html, url)
        writer.writerow([url, company_name, company_logo])