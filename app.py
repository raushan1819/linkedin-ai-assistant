from linkedin_post import publish_linkedin_post
from linkedin_callback import connect_linkedin
from application_tracker import save_job_to_tracker
from live_job_search import search_jobs
from career_intelligence import create_career_prompt
from xmlrpc import server
from application_tracker import load_applications, add_application, update_status, delete_application
from job_assistant import  create_job_prompt
from memory import load_memory, save_memory, get_context, clear_memory
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import json
from datetime import datetime, date
from pathlib import Path

load_dotenv()

st.set_page_config(
    page_title="LinkedIn AI Assistant 6.0",
    page_icon="🤖",
    layout="wide"
)
from pathlib import Path

css_file = Path(__file__).resolve().parent / "style.css"

if css_file.exists():
    st.markdown(
        f"<style>{css_file.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

BASE = Path(__file__).resolve().parent
DATA = BASE / "assistant_data"
DATA.mkdir(exist_ok=True)

def load_data(name, default):
    path = DATA / name
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            st.warning(f"Could not read {name}")
    return default

def save_data(name, data):
    path = DATA / name
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

profile = load_data("profile.json", {
    "name": "Raushan Kumar",
    "education": "B.Tech CSE",
    "college": "WCTM Gurugram",
    "skills": "C Programming, Python",
    "goal": "Software Developer"
})

history = load_data("history.json", [])
reminders = load_data("reminders.json", [])

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key missing!")
    st.stop()

client = genai.Client(api_key=api_key)

st.markdown("""
<style>
.stApp {
    background-color: #0b1220;
    color: #ffffff;
}
[data-testid="stSidebar"] {
    background-color: #111c30;
}
.stButton > button {
    border-radius: 10px;
    background-color: #0a66c2;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #152238;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🤖 LinkedIn AI")
st.sidebar.caption("Version 6.0")
def open_job_match(job):
    st.session_state["selected_job"] = job
    st.session_state.pop("job_match_result", None)
    st.session_state["auto_analyze_job"] = True
    st.session_state["navigation"] = "AI Job Match"
    st.session_state["selected_job"] = job
    st.session_state.pop("job_match_result", None)
    st.session_state["navigation"] = "AI Job Match"

st.sidebar.markdown("## 🤖 LinkedIn AI Assistant")
st.sidebar.caption("Personal Career Intelligence | V7.0")

st.sidebar.divider()

with st.sidebar.container(border=True):
    st.markdown("### 👤 My Profile")
    st.write(profile.get("name") or "Raushan")
    st.caption(profile.get("education") or "B.Tech CSE")
    st.caption(profile.get("college") or "WCTM Gurugram")

st.sidebar.divider()
st.sidebar.markdown("### 🧭 Navigation")
st.sidebar.divider()

st.sidebar.markdown("### ⚙️ System Information")
st.sidebar.caption("Version: 7.0")
st.sidebar.caption("AI Engine: Google Gemini")
st.sidebar.caption("Storage: Local Database")
st.sidebar.caption("Developed by Raushan Kumar")

st.sidebar.markdown("---")
st.sidebar.caption("© 2026 LinkedIn AI Assistant")
def open_post_publisher(content):
    st.session_state["publisher_content"] = content
    st.session_state["navigation"] = "LinkedIn Post Publisher"
page = st.sidebar.radio("Navigation", [
        "Dashboard",
            "LinkedIn Account",
            "LinkedIn Post Publisher",
        "AI Post Generator",
        "Profile Improvement",
        "Hashtag Generator",
    "30-Day Content Planner",
    "Internship Preparation",
    "AI Chat Assistant",
    "Post Reminders",
    "Saved History",

"AI Memory",    
"Resume & ATS Analyzer",
"Job & Internship Assistant",
"Application Tracker",
"Career Intelligence",
"Live Job Search",
"India Job Search",
"AI Job Match",
"Profile Settings"
], key="navigation")

model = st.sidebar.text_input(
    "Gemini Model",
    "gemini-3.5-flash-lite"
)

def generate_ai(task, request, tone):
    prompt = f"""
    You are a professional LinkedIn AI assistant.

    User profile:
    {json.dumps(profile)}

    Task: {task}
    Request: {request}
    Tone: {tone}

    Provide practical and professional results.
    Never invent achievements, skills or experience.
    """

    try:
        if task == "AI Chat Assistant":
            prompt += "\n\nPrevious conversations:\n"
            prompt += get_context()
        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        result = response.text

        if not result:
            st.warning("No response received.")
            return

        if task == "AI Chat Assistant":
            save_memory(request, result)

        history.append({
            "date": datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            ),
            "feature": task,
            "request": request,
            "response": result
        })

        save_data("history.json", history)
        st.session_state["result"] = result
        st.session_state["result_page"] = task

    except Exception as e:
        st.error(f"AI Error: {e}")

def create_match_prompt(education, skills, goal, job_title, company, description):
    return f"""
    Assess the candidate's suitability for the job using only the information below.
    Do not invent qualifications or experience. Clearly distinguish stated facts
    from recommendations, and provide an honest match summary, relevant strengths,
    skill gaps, and actionable next steps.

    Candidate education: {education}
    Candidate skills: {skills}
    Career goal: {goal}

    Job title: {job_title}
    Company: {company}
    Job description:
    {description}
    """

if page == "Dashboard":

    from application_tracker import load_applications

    name = profile.get("name") or "Raushan"

    st.title(f"Welcome, {name} 👋")
    st.caption("Your AI-powered personal career workspace")
    st.markdown("**LinkedIn AI Assistant V7.0**")

    applications = load_applications()

    total = len(applications)

    saved = sum(
        1 for app in applications
        if app.get("status") == "Not Applied"
    )

    applied = sum(
        1 for app in applications
        if app.get("status") == "Applied"
    )

    interviews = sum(
        1 for app in applications
        if app.get("status", "").lower().startswith("interview")
    )

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    col1.metric("Total Applications", total)
    col2.metric("Saved Jobs", saved)
    col3.metric("Applied Jobs", applied)
    col4.metric("Interviews", interviews)

    st.divider()

    st.subheader("📊 Application Progress")

    submitted = sum(
        1 for app in applications
        if app.get("status", "") not in ("", "Not Applied")
    )

    progress = submitted / total if total else 0

    st.progress(progress)

    st.caption(
        f"Application rate: {progress * 100:.0f}%"
    )

    st.divider()

    st.subheader("🚀 Quick Access")

    def navigate(target):
        st.session_state["navigation"] = target

    left, right = st.columns(2)

    left.button(
        "🔍 Find Jobs in India",
        use_container_width=True,
        on_click=navigate,
        args=("India Job Search",)
    )

    right.button(
        "📄 Resume Analyzer",
        use_container_width=True,
        on_click=navigate,
        args=("Resume & ATS Analyzer",)
    )

    left.button(
        "🧠 Career Intelligence",
        use_container_width=True,
        on_click=navigate,
        args=("Career Intelligence",)
    )

    right.button(
        "📋 Application Tracker",
        use_container_width=True,
        on_click=navigate,
        args=("Application Tracker",)
    )

    left.button(
        "✨ Generate AI Post",
        use_container_width=True,
        on_click=navigate,
        args=("AI Post Generator",)
    )

    right.button(
        "🤖 AI Chat Assistant",
        use_container_width=True,
        on_click=navigate,
        args=("AI Chat Assistant",)
    )

    st.divider()

    st.subheader("🎯 Your Career Goal")

    st.info(
        profile.get("goal") or "Set your career goal in Profile Settings."
    )

elif page == "LinkedIn Post Publisher":

    st.title("🚀 LinkedIn Post Publisher")
    st.caption("Write, review and publish your LinkedIn posts.")

    token = st.session_state.get("linkedin_token")
    user = st.session_state.get("linkedin_profile", {})

    if not token or not user.get("sub"):

        st.warning("Connect your LinkedIn account first.")

    else:

        st.success(
            f"Connected as {user.get('name', 'LinkedIn Member')}"
        )

        content = st.text_area(
            "Write or paste your LinkedIn post",
            height=300,
            max_chars=3000,
            key="publisher_content"
        )

        st.caption(f"{len(content)} / 3000 characters")

        st.subheader("Post Preview")

        if content.strip():
            st.text(content)
        else:
            st.info("Your post preview will appear here.")

        st.caption("Visibility: Public")

        approved = st.checkbox(
            "I approve publishing this post publicly."
        )

        if st.button(
            "Publish to LinkedIn",
            disabled=not approved or not content.strip()
        ):

            with st.spinner("Publishing your post..."):

                try:
                    result = publish_linkedin_post(
                        token,
                        user["sub"],
                        content
                    )

                    st.success("Post published successfully!")

                    if result.get("post_id"):
                        st.caption(result["post_id"])

                except Exception as e:
                    st.error(str(e))

elif page == "LinkedIn Account":

    st.title("🔗 LinkedIn Account")
    st.caption("Secure LinkedIn Account Integration")

    if st.session_state.get("linkedin_profile"):

        user = st.session_state["linkedin_profile"]

        st.success("LinkedIn Account Connected")

        if user.get("picture"):
            st.image(user["picture"], width=100)

        st.subheader(user.get("name", "LinkedIn Member"))

        st.write("First Name:", user.get("given_name", ""))
        st.write("Last Name:", user.get("family_name", ""))

        if st.button("Disconnect LinkedIn"):

            for key in [
                "linkedin_profile",
                "linkedin_token",
                "linkedin_state",
                "linkedin_login_url"
            ]:
                st.session_state.pop(key, None)

            st.rerun()

    else:

        st.info("Your LinkedIn account is not connected.")

        if st.button("Connect LinkedIn Account"):

            with st.spinner("Complete LinkedIn login in your browser..."):

                try:
                    token_data, user = connect_linkedin()

                    st.session_state["linkedin_token"] = (
                        token_data["access_token"]
                    )

                    st.session_state["linkedin_profile"] = user

                    st.rerun()

                except Exception:
                    st.error(
                        "LinkedIn connection failed. "
                        "Check credentials, redirect URL and permissions."
                    )

elif page == "Profile Settings":

    st.title("👤 Profile Settings")

    with st.form("profile_form"):

        name = st.text_input(
            "Full Name", profile["name"]
        )

        education = st.text_input(
            "Education", profile["education"]
        )

        college = st.text_input(
            "College", profile["college"]
        )

        skills = st.text_area(
            "Skills", profile["skills"]
        )

        goal = st.text_input(
            "Career Goal", profile["goal"]
        )

        if st.form_submit_button("Save Profile"):

            profile = {
                "name": name,
                "education": education,
                "college": college,
                "skills": skills,
                "goal": goal
            }

            save_data("profile.json", profile)
            st.success("Profile saved!")

elif page == "Resume & ATS Analyzer":
    st.title("Resume & ATS Analyzer")

    st.info("Upload your resume for AI analysis.")

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    job_role = st.text_input(
        "Target Job Role",
        "Software Developer Intern"
    )

    job_description = st.text_area(
        "Job Description (Optional)",
        height=150
    )

    st.caption(
        "Resume text will be sent to Gemini AI."
    )

    consent = st.checkbox(
        "I agree to AI processing of my resume"
    )

    if st.button("Analyze Resume", disabled=not consent):
        if uploaded_file is None:
            st.warning("Please upload your resume.")

        elif not job_role.strip():
            st.warning("Enter your target job role.")

        else:
            try:
                resume_text = extract_resume_text(
                    uploaded_file
                )

                if not resume_text:
                    st.warning(
                        "No readable text found in PDF."
                    )

                else:
                    prompt = create_resume_prompt(
                        resume_text,
                        job_role,
                        job_description
                    )

                    with st.spinner("Analyzing resume..."):
                        generate_ai(
                            "Resume & ATS Analyzer",
                            prompt,
                            "Professional"
                        )

            except Exception as e:
                st.error(f"Analysis failed: {e}")

elif page == "Application Tracker":
    st.title("📋 Job & Internship Application Tracker")

    statuses = [
        "Not Applied",
        "Applied",
        "Under Review",
        "Interview Scheduled",
        "Selected",
        "Rejected"
    ]

    applications = load_applications()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Applications", len(applications))

    col2.metric(
        "Interviews",
        sum(a["status"] == "Interview Scheduled"
            for a in applications)
    )

    col3.metric(
        "Selected",
        sum(a["status"] == "Selected"
            for a in applications)
    )

    st.divider()

    with st.form("new_application"):
        st.subheader("Add New Application")

        company = st.text_input("Company Name")
        role = st.text_input("Job or Internship Role")
        link = st.text_input("Application Link")
        status = st.selectbox("Application Status", statuses)

        interview = st.text_input(
            "Interview Date (YYYY-MM-DD)"
        )

        follow_up = st.text_input(
            "Follow-up Date (YYYY-MM-DD)"
        )

        notes = st.text_area("Personal Notes")

        submitted = st.form_submit_button(
            "Save Application"
        )

        if submitted:
            if company.strip() and role.strip():
                add_application(
                    company, role, link, status,
                    interview, follow_up, notes
                )
                st.rerun()
            else:
                st.warning("Enter company name and role.")

    st.divider()
    st.subheader("Saved Applications")

    if not applications:
        st.info("No applications added yet.")

    for app in applications:
        with st.expander(
            f"{app['company']} - {app['role']}"
        ):
            st.write("Date:", app["date"])
            st.write("Status:", app["status"])
            st.write("Link:", app["link"])
            st.write("Interview:", app["interview_date"])
            st.write("Follow-up:", app["follow_up"])
            st.write("Notes:", app["notes"])

            new_status = st.selectbox(
                "Update Status",
                statuses,
                index=statuses.index(app["status"]),
                key="status_" + app["id"]
            )

            col1, col2 = st.columns(2)

            if col1.button(
                "Update",
                key="update_" + app["id"]
            ):
                update_status(app["id"], new_status)
                st.rerun()

            confirm = st.checkbox(
                "Confirm deletion",
                key="confirm_" + app["id"]
            )

            if col2.button(
                "Delete",
                key="delete_" + app["id"],
                disabled=not confirm
            ):
                delete_application(app["id"])
                st.rerun()

elif page == "AI Memory":
    st.title("🧠 AI Memory Dashboard")

    memories = load_memory()

    st.metric("Saved Conversations", len(memories))

    search = st.text_input("Search Memory")

    for item in reversed(memories):
        if search.lower() in (
            item["user"] + item["assistant"]
        ).lower():
            with st.expander(item["user"][:80]):
                st.caption(item["timestamp"])
                st.write("User:", item["user"])
                st.write("AI:", item["assistant"])

    st.download_button(
        "Export Memory",
        json.dumps(memories, indent=4),
        file_name="ai_memory.json"
    )

    st.divider()

    confirm = st.checkbox("Confirm memory deletion")

    if st.button("Clear AI Memory", disabled=not confirm):
        clear_memory()
        st.rerun()


elif page == "Career Intelligence":
    st.title("🧠 AI Career Intelligence")
    st.write("Build your personalized career strategy.")

    education = st.text_input(
        "Education",
        value="B.Tech CSE - First Year"
    )

    skills = st.text_area(
        "Current Skills",
        placeholder="C, Python, Git, GitHub...",
        height=120
    )

    goal = st.text_input(
        "Career Goal",
        value="Software Developer"
    )

    task = st.selectbox(
        "Select Career Tool",
        [
            "Skill Gap Analysis",
            "Career Roadmap",
            "Job Recommendations",
            "Project Recommendations",
            "Certification Recommendations"
        ]
    )

    if st.button("Generate Career Strategy"):

        if not skills.strip() or not goal.strip():
            st.warning("Please enter your skills and career goal.")

        else:
            prompt = create_career_prompt(
                education, skills, goal, task
            )

            with st.spinner("AI is preparing your career strategy..."):

                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    st.session_state["career_result"] = response.text

                except Exception as e:
                    st.error(str(e))

    if st.session_state.get("career_result"):

        st.markdown(st.session_state["career_result"])

        st.download_button(
            "Download Career Strategy",
            st.session_state["career_result"],
            file_name="career_strategy.txt"
        )
elif page == "AI Job Match":
    selected_job = st.session_state.get("selected_job", {})

    st.title("🎯 AI Job Suitability Analyzer")
    st.write("Analyze your suitability for a job.")

    education = st.text_input(
        "Education",
        value=profile.get("education", "")
    )

    skills = st.text_area(
        "Your Skills",
        value=profile.get("skills", ""),
        placeholder="C, Python, Git, GitHub..."
    )

    goal = st.text_input(
        "Career Goal",
        value=profile.get("goal", "")
    )

    job_title = st.text_input(
        "Job Title",
        value=selected_job.get("title", "")
    )

    company = st.text_input(
        "Company Name",
        value=selected_job.get("company", "")
    )

    description = st.text_area(
        "Job Description",
        value=selected_job.get("description", ""),
        height=250
    )

    manual_analyze = st.button("Analyze Job Match")
    auto_analyze = st.session_state.pop(
        "auto_analyze_job", False
    )

    if manual_analyze or auto_analyze:

        if not all([
            education.strip(),
            skills.strip(),
            goal.strip(),
            job_title.strip(),
            company.strip(),
            description.strip()
        ]):
            st.warning("Please fill all fields.")

        else:
            prompt = create_match_prompt(
                education,
                skills,
                goal,
                job_title,
                company,
                description
            )

            with st.spinner("Analyzing job suitability..."):

                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    st.session_state["job_match_result"] = response.text

                except Exception as e:
                    st.session_state.pop("job_match_result", None)
                    st.error(str(e))

    if st.session_state.get("job_match_result"):

        st.markdown(st.session_state["job_match_result"])

        st.download_button(
            "Download Job Match Report",
            st.session_state["job_match_result"],
            file_name="job_match_report.txt"
        )

elif page == "India Job Search":

    st.title("🇮🇳 India Job & Internship Search")

    st.write("Find career opportunities across India.")

    keyword = st.text_input(
        "Job Role or Skill",
        placeholder="Software Developer, Python..."
    )

    location = st.selectbox(
        "Select Location",
        [
            "All India",
            "Gurugram",
            "Delhi",
            "Noida",
            "Bengaluru",
            "Hyderabad",
            "Pune",
            "Mumbai",
            "Chennai",
            "Patna"
        ]
    )

    category = st.selectbox(
        "Opportunity Type",
        [
            "All Jobs",
            "Internship",
            "Fresher",
            "Entry Level"
        ]
    )

    limit = st.slider(
        "Number of Results",
        5, 50, 10
    )

    if st.button("Search India Jobs"):

        if not keyword.strip():
            st.warning("Enter a job role or skill.")

        else:
            query = keyword.strip()

            if category != "All Jobs":
                query += " " + category

            city = "" if location == "All India" else location

            with st.spinner("Searching jobs in India..."):

                try:
                    st.session_state["india_jobs"] = (
                        search_india_jobs(
                            query, city, limit
                        )
                    )

                except Exception as e:
                    st.session_state.pop("india_jobs", None)
                    st.error(str(e))

    if "india_jobs" in st.session_state:

        jobs = st.session_state["india_jobs"]

        st.metric("Jobs Found", len(jobs))

        if not jobs:
            st.info("No matching opportunities found.")

        for i, job in enumerate(jobs):

            with st.container(border=True):

                st.subheader(job["title"])

                st.write("Company:", job["company"])

                st.write("Location:", job["location"])

                st.write("Published:", job["date"])

                with st.expander("Job Description"):
                    st.write(job["description"])

                st.caption("Source: Adzuna")

                if job["url"]:
                    st.link_button(
                        "View Job & Apply",
                        job["url"]
                    )

                st.button(
                    "Analyze Job with AI",
                    key=f"india_analyze_{i}",
                    on_click=open_job_match,
                    args=(job,)
                )
                if st.button(
                    "Save to Application Tracker",
                    key=f"india_save_{i}"
                ):
                    success, message = save_job_to_tracker(job)

                    if success:
                        st.success(message)
                    else:
                        st.warning(message)
elif page == "Live Job Search":

    st.title("🔍 Live Job & Internship Search")

    st.write("Find remote job opportunities.")

    keyword = st.text_input(
        "Job Role or Skill",
        placeholder="Python, Software Developer, Intern..."
    )

    limit = st.slider(
        "Number of Results",
        min_value=5,
        max_value=50,
        value=10
    )

    if st.button("Search Live Jobs"):

        if not keyword.strip():
            st.warning("Please enter a job role.")

        else:
            with st.spinner("Searching live jobs..."):

                try:
                    st.session_state["live_jobs"] = search_jobs(
                        keyword, limit
                    )

                except Exception as e:
                    st.session_state.pop("live_jobs", None)
                    st.error(str(e))

    if "live_jobs" in st.session_state:

        jobs = st.session_state["live_jobs"]

        st.metric("Jobs Found", len(jobs))

        if not jobs:
            st.info("No matching jobs found.")

        for job in jobs:

            with st.container(border=True):

                st.subheader(job["title"])

                st.write("Company:", job["company"])

                st.write("Location:", job["location"])

                st.write("Job Type:", job["job_type"])

                st.write("Salary:", job["salary"])

                st.write("Published:", job["date"])

                st.caption("Source: Remotive")

                if job["url"]:
                    st.link_button(
                        "View Job & Apply",
                        job["url"]
                    )
                st.button(
                    "Analyze Job with AI",
                    key=f"analyze_job_{jobs.index(job)}",
                    on_click=open_job_match,
                    args=(job,)
                )
                if st.button(
                    "Save to Application Tracker",
                    key=f"live_save_{jobs.index(job)}"
                ):
                    success, message = save_job_to_tracker(job)

                    if success:
                        st.success(message)
                    else:
                        st.warning(message)

                st.divider()
elif page == "Job & Internship Assistant":
    st.title("💼 AI Job & Internship Assistant")

    st.write("Prepare for your next career opportunity.")

    job_description = st.text_area(
        "Paste Job Description",
        height=200
    )

    resume = st.text_area(
        "Paste Your Resume",
        height=200
    )

    task = st.selectbox(
        "Select AI Task",
        [
            "Job Analysis",
            "Resume Matching",
            "Cover Letter",
            "HR Message",
            "Interview Preparation"
        ]
    )

    if st.button("Generate AI Response"):
        if not job_description.strip():
            st.warning("Please enter a job description.")
        else:
            prompt = create_job_prompt(
                job_description, resume, task
            )

            with st.spinner("AI is analyzing..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    st.markdown(response.text)

                    st.download_button(
                        "Download Result",
                        response.text,
                        file_name="job_analysis.txt"
                    )

                except Exception as e:
                    st.error(str(e))
    st.title("🧠 AI Memory Dashboard")

    memories = load_memory()

    st.metric("Saved Conversations", len(memories))

    search = st.text_input("Search Memory")

    for item in reversed(memories):
        if search.lower() in (
            item["user"] + item["assistant"]
        ).lower():
            with st.expander(item["user"][:80]):
                st.caption(item["timestamp"])
                st.write("User:", item["user"])
                st.write("AI:", item["assistant"])

    st.download_button(
        "Export Memory",
        json.dumps(memories, indent=4),
        file_name="ai_memory.json"
    )

    st.divider()

    confirm = st.checkbox("Confirm memory deletion")

    if st.button("Clear AI Memory", disabled=not confirm):
        clear_memory()
        st.rerun()


elif page == "Saved History":
    "AI Memory",

    st.title("📚 Saved AI History")

    if not history:
        st.info("No saved responses yet.")

    for i, item in enumerate(reversed(history)):

        with st.expander(
            f"{item['feature']} | {item['date']}"
        ):
            st.write("Request:", item["request"])
            st.markdown(item["response"])

            st.download_button(
                "Download",
                item["response"],
                file_name=f"response_{i}.txt",
                key=f"download_{i}"
            )

    confirm = st.checkbox(
        "Confirm deletion of all history"
    )

    if st.button("Clear History", disabled=not confirm):
        save_data("history.json", [])
        st.session_state.pop("result", None)
        st.rerun()

elif page == "Post Reminders":

    st.title("🔔 LinkedIn Post Reminders")

    with st.form("reminder_form"):

        title = st.text_input("Reminder Title")
        reminder_date = st.date_input(
            "Select Date", date.today()
        )
        reminder_time = st.time_input("Select Time")
        if st.form_submit_button("Add Reminder"):

            if title.strip():
                reminders.append({
                    "title": title.strip(),
                    "date": str(reminder_date),
                    "time": reminder_time.strftime("%H:%M"),
                    "done": False
                })

                save_data("reminders.json", reminders)
                st.rerun()
            else:
                st.warning("Enter a reminder title.")

    for i, reminder in enumerate(reminders):

        completed = st.checkbox(
                        f"{reminder['date']} - {reminder.get('time', '00:00')} - {reminder['title']}",
            value=reminder["done"],
            key=f"reminder_{i}"
        )

        if completed != reminder["done"]:
            reminders[i]["done"] = completed
            save_data("reminders.json", reminders)
            st.rerun()

else:

    st.title(page)

    suggestions = {
        "AI Post Generator":
            "Write a post about my latest project.",
        "Profile Improvement":
            "Improve my LinkedIn headline and About section.",
        "Hashtag Generator":
            "Suggest hashtags for a Python project.",
        "30-Day Content Planner":
            "Create a 30-day LinkedIn content calendar.",
        "Internship Preparation":
            "Help me prepare for software internships.",
        "AI Chat Assistant":
            "How can I improve my professional profile?"
    }

    request = st.text_area(
        "Enter your request",
        placeholder=suggestions.get(page, ""),
        height=180,
        key=f"request_{page}"
    )

    tone = st.selectbox("Writing Style", [
        "Professional",
        "Friendly",
        "Creative",
        "Formal",
        "Simple"
    ])

    if st.button("Generate AI Response"):

        if request.strip():
            with st.spinner("AI is working..."):
                generate_ai(page, request, tone)
        else:
            st.warning("Please enter your request.")

    if (
        st.session_state.get("result")
        and st.session_state.get("result_page") == page
    ):

        st.subheader("AI Response")
        if page == "AI Post Generator":
            st.button(
                "🚀 Send to LinkedIn Publisher",
                key="send_to_publisher",
                on_click=open_post_publisher,
                args=(st.session_state["result"],)
            )

        st.markdown(st.session_state["result"])

        st.code(
            st.session_state["result"],
            language=None
        )

        st.download_button(
            "Download Response",
            st.session_state["result"],
            file_name="linkedin_response.txt"
        )

st.sidebar.divider()
st.sidebar.caption("Developed by Raushan Kumar")
st.sidebar.caption("Powered by Gemini AI")
from resume_analyzer import extract_resume_text, create_resume_prompt
from job_assistant import create_job_prompt
from application_tracker import (
    load_applications,
    add_application,
    update_status,
    delete_application
)
from india_job_search import search_india_jobs
from linkedin_auth import (
    generate_state,
    get_login_url,
    get_access_token,
    get_linkedin_profile
)