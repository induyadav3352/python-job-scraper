# Python Job Listings Scraper

A beginner-friendly Python web scraper that collects job listings from the Fake Python Jobs website.

## Project Overview

This project scrapes job information from the Fake Python Jobs website and saves the extracted data into a CSV file.

### Website

https://realpython.github.io/fake-jobs/

## Features

- Extracts job titles.
- Extracts company names.
- Extracts job locations.
- Extracts job detail page URLs.
- Saves all collected information into a CSV file.
- Handles missing information safely.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- CSV Module

## Installation

1. Clone this repository:

```bash
git clone https://github.com/induyadav3352/python-job-scraper
```

2. Navigate to the project folder:

```bash
cd python-job-listings-scraper
```

3. Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Run

Run the following command:

```bash
python scraper.py
```

After successful execution, a `jobs.csv` file will be created containing the scraped job listings.

## Output

The CSV file contains the following columns:

- Job Title
- Company Name
- Location
- Job URL

## Project Page

https://roadmap.sh/projects/job-listings-scraper