import json
from pathlib import Path
from datetime import datetime
from uuid import uuid4

DATA_DIR = Path(__file__).resolve().parent / "assistant_data"
DATA_DIR.mkdir(exist_ok=True)

TRACKER_FILE = DATA_DIR / "applications.json"


def load_applications():
    if TRACKER_FILE.exists():
        with open(TRACKER_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


def save_applications(applications):
    with open(TRACKER_FILE, "w", encoding="utf-8") as file:
        json.dump(applications, file, indent=4)


def add_application(company, role, link, status,
                    interview_date="", follow_up="", notes=""):

    applications = load_applications()

    application = {
        "id": str(uuid4()),
        "company": company,
        "role": role,
        "link": link,
        "status": status,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "interview_date": interview_date,
        "follow_up": follow_up,
        "notes": notes
    }

    applications.append(application)
    save_applications(applications)


def update_status(application_id, status):
    applications = load_applications()

    for application in applications:
        if application["id"] == application_id:
            application["status"] = status
            break

    save_applications(applications)


def delete_application(application_id):
    applications = load_applications()

    applications = [
        app for app in applications
        if app["id"] != application_id
    ]

    save_applications(applications)


def save_job_to_tracker(job):

    applications = load_applications()

    company = job.get("company", "").strip()
    role = job.get("title", "").strip()
    link = job.get("url", "").strip()

    if not company or not role:
        return False, "Job details are incomplete."

    for app in applications:

        same_link = (
            bool(link)
            and app.get("link", "").strip() == link
        )

        same_job = (
            app.get("company", "").strip().lower()
            == company.lower()
            and app.get("role", "").strip().lower()
            == role.lower()
        )

        if same_link or same_job:
            return False, "Job already saved in tracker."

    add_application(
        company=company,
        role=role,
        link=link,
        status="Not Applied",
        notes="Source: " + job.get("source", "Unknown")
    )

    return True, "Job successfully saved!"