import os
import requests
from dotenv import load_dotenv
from bs4 import BeautifulSoup

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

API_URL = "https://api.adzuna.com/v1/api/jobs/in/search/1"


def search_india_jobs(keyword, location="", limit=20):

    if not APP_ID or not APP_KEY:
        raise RuntimeError("Adzuna credentials missing.")

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": limit,
        "what": keyword,
        "where": location,
        "content-type": "application/json"
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=30
        )

    except requests.RequestException:
        raise RuntimeError(
            "Unable to connect to Adzuna API."
        ) from None

    if response.status_code != 200:
        raise RuntimeError(
            f"API Error: {response.status_code}"
        )

    data = response.json()
    results = []

    for job in data.get("results", []):

        results.append({
            "title": job.get("title", ""),
            "company": job.get(
                "company", {}
            ).get("display_name", ""),
            "location": job.get(
                "location", {}
            ).get("display_name", ""),
            "description": BeautifulSoup(
                job.get("description") or "",
                "html.parser"
            ).get_text(separator=" ", strip=True),
            "salary_min": job.get("salary_min"),
            "salary_max": job.get("salary_max"),
            "date": job.get("created", ""),
            "url": job.get("redirect_url", ""),
            "source": "Adzuna"
        })

    return results


if __name__ == "__main__":

    jobs = search_india_jobs(
        "Software Developer Intern",
        "",
        5
    )

    print("Jobs Found:", len(jobs))

    for job in jobs:
        print("Title:", job["title"])
        print("Company:", job["company"])
        print("Location:", job["location"])
        print("Apply:", job["url"])
        print("-" * 40)