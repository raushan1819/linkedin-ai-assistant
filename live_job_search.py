import requests
from bs4 import BeautifulSoup

API_URL = "https://remotive.com/api/remote-jobs"


def clean_description(description):
    return BeautifulSoup(
        description or "",
        "html.parser"
    ).get_text(separator=" ", strip=True)


def search_jobs(keyword, limit=20):
    try:
        response = requests.get(
            API_URL,
            params={
                "search": keyword,
                "limit": limit
            },
            timeout=20
        )

        response.raise_for_status()

        data = response.json()
        results = []

        for job in data.get("jobs", []):
            results.append({
                "title": job.get("title", ""),
                "company": job.get("company_name", ""),
                "location": job.get(
                    "candidate_required_location", ""
                ),
                "job_type": job.get("job_type", ""),
                "salary": job.get("salary") or "Not disclosed",
                "date": job.get("publication_date", ""),
                "url": job.get("url", ""),
                "description": clean_description(job.get("description", "")),
                "source": "Remotive"
            })

        return results

    except requests.RequestException as e:
        raise RuntimeError(
            f"Job search failed: {e}"
        ) from e


if __name__ == "__main__":
    jobs = search_jobs("Python", 5)

    print("Jobs Found:", len(jobs))

    for job in jobs:
        print(job["title"])
        print(job["company"])
        print(job["url"])
        print("-" * 40)
