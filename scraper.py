import requests
import csv
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Website URL
URL = "https://realpython.github.io/fake-jobs/"

# Request website
response = requests.get(URL, timeout=15)

# Check whether website opened successfully
response.raise_for_status()

# Read HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all job cards
job_cards = soup.select("#ResultsContainer .card-content")

# Store job details
jobs = []

# Extract information from each job
for card in job_cards:

    title_element = card.select_one("h2.title")
    company_element = card.select_one("h3.company")
    location_element = card.select_one("p.location")

    # Find Apply link
    apply_link = card.select_one("a.card-footer-item[href]")

    # Extract text safely
    title = title_element.get_text(strip=True) if title_element else "N/A"

    company = company_element.get_text(strip=True) if company_element else "N/A"

    location = location_element.get_text(strip=True) if location_element else "N/A"

    job_url = urljoin(URL, apply_link["href"]) if apply_link else "N/A"

    # Save job details
    jobs.append({
        "Job Title": title,
        "Company Name": company,
        "Location": location,
        "Job URL": job_url
    })

# Save data into CSV file
with open("jobs.csv", "w", newline="", encoding="utf-8-sig") as file:

    fieldnames = ["Job Title", "Company Name", "Location", "Job URL"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(jobs)

# Display results
print(f"Successfully scraped {len(jobs)} jobs!")

print("Data saved in jobs.csv")