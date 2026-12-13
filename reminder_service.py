import json
import time
from pathlib import Path
from datetime import datetime, timedelta
from winotify import Notification, audio

BASE = Path(__file__).resolve().parent
DATA = BASE / "assistant_data"
DATA.mkdir(exist_ok=True)

REMINDERS = DATA / "reminders.json"
APPLICATIONS = DATA / "applications.json"
SENT = DATA / "sent_notifications.json"


def load_json(path):
    if path.exists():
        return json.loads(
            path.read_text(encoding="utf-8")
        )
    return []


def send_notification(title, message, notification_id, sent):

    if notification_id in sent:
        return

    toast = Notification(
        app_id="LinkedIn AI Assistant",
        title=title,
        msg=message,
        duration="long"
    )

    toast.set_audio(audio.Default, loop=False)
    toast.show()

    sent.append(notification_id)

    SENT.write_text(
        json.dumps(sent, indent=2),
        encoding="utf-8"
    )

    print("Notification sent:", title)


def check_post_reminders(sent, now):

    reminders = load_json(REMINDERS)

    for reminder in reminders:
        try:
            reminder_time = reminder.get("time", "00:00")

            scheduled = datetime.strptime(
                reminder["date"] + " " + reminder_time,
                "%Y-%m-%d %H:%M"
            )

            old_id = (
                reminder["title"] + "|" +
                reminder["date"]
            )

            reminder_id = old_id + "|" + reminder_time

            if (
                not reminder.get("done", False)
                and scheduled <= now
                and old_id not in sent
            ):
                send_notification(
                    "LinkedIn Scheduled Reminder",
                    reminder["title"],
                    reminder_id,
                    sent
                )

        except Exception as e:
            print("Post reminder error:", e)


def check_application_reminders(sent, now):

    applications = load_json(APPLICATIONS)
    today = now.date()

    for app in applications:

        if app.get("status") in [
            "Rejected", "Selected", "Not Applied"
        ]:
            continue

        company = app.get("company", "")
        role = app.get("role", "")
        app_id = app["id"]

        interview = app.get("interview_date", "")
        follow_up = app.get("follow_up", "")

        if interview:
            try:
                interview_date = datetime.strptime(
                    interview, "%Y-%m-%d"
                ).date()

                if today == interview_date - timedelta(days=1):

                    send_notification(
                        "Interview Tomorrow",
                        f"{company} - {role}",
                        f"{app_id}|interview_tomorrow|{interview}",
                        sent
                    )

                if today == interview_date:

                    send_notification(
                        "Interview Today",
                        f"{company} - {role}",
                        f"{app_id}|interview_today|{interview}",
                        sent
                    )

            except ValueError:
                print("Invalid interview date:", company)

        if follow_up:
            try:
                follow_date = datetime.strptime(
                    follow_up, "%Y-%m-%d"
                ).date()

                if today == follow_date:

                    send_notification(
                        "Application Follow-up",
                        f"Follow up with {company} for {role}",
                        f"{app_id}|follow_up|{follow_up}",
                        sent
                    )

            except ValueError:
                print("Invalid follow-up date:", company)


print("Smart Reminder Service V6 Started")

while True:
    try:
        sent = load_json(SENT)
        now = datetime.now()

        check_post_reminders(sent, now)
        check_application_reminders(sent, now)

    except Exception as e:
        print("Error:", e)

    time.sleep(10)