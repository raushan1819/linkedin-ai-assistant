# 🚀 LinkedIn AI Assistant V7.0

An AI-powered career management and LinkedIn assistant built using Python, Streamlit and Gemini AI.

Developed by **Raushan Kumar**.

## ✨ Key Features

- AI-powered LinkedIn Post Generator
- Direct LinkedIn Post Publishing
- OAuth 2.0 Authentication
- LinkedIn Profile Improvement
- Hashtag Generator
- 30-Day Content Planner
- Resume and ATS Analyzer
- AI Career Intelligence
- Live Job and Internship Search
- AI Job Suitability Analyzer
- Application Tracker
- Automatic Reminder Notifications
- AI Memory and Saved History
- Windows Desktop Application
- Professional Dark Mode Interface

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Streamlit | User Interface |
| Gemini AI | Artificial Intelligence |
| LinkedIn API | Authentication and Publishing |
| Adzuna API | India Job Search |
| Remotive API | Remote Job Search |
| PyWebView | Desktop Interface |
| PyInstaller | EXE Launcher |
| JSON | Local Data Storage |
| CSS | Interface Styling |

## ⚙️ Installation

### Prerequisites

- Windows 10 or Windows 11
- Python 3.13
- Git
- Required API credentials

### 1. Clone the repository

```powershell
git clone https://github.com/raushan1819/linkedin-ai-assistant.git
cd linkedin-ai-assistant
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

```powershell
Copy-Item .env.example .env
```

Add your own API credentials to the local .env file.

Required environment variables:

- GEMINI_API_KEY
- ADZUNA_APP_ID
- ADZUNA_APP_KEY
- LINKEDIN_CLIENT_ID
- LINKEDIN_CLIENT_SECRET

Never share or commit API credentials.

Configure the following authorized redirect URL in your LinkedIn Developer App:

http://localhost:8765/callback

### 5. Launch the desktop application

```powershell
python desktop_app.py
```

### 6. Alternative browser mode

```powershell
python -m streamlit run app.py --server.address 127.0.0.1
```

## 🔐 Security

- OAuth 2.0 authentication with state verification.
- API credentials stored locally.
- Explicit approval before publishing posts.
- Personal data excluded from source uploads.
- Basic secret scanning and Bandit security checks performed.
- Full security audit pending.

## 📌 Current Limitations

- LinkedIn login is session-based.
- Text-based LinkedIn publishing only.
- Desktop launcher requires the project environment.
- API usage is subject to provider limits.
- Fresh installation testing is pending.
- Private repository requires authorized access.

## 🔮 Future Roadmap

- Secure persistent login
- Scheduled LinkedIn publishing
- Image-based posts
- Voice-controlled AI assistant
- Advanced career analytics
- Standalone Windows installer

## 👨‍💻 Developer

**Raushan Kumar**

B.Tech Computer Science and Engineering

Aspiring Software Developer

GitHub: https://github.com/raushan1819

## 📊 Project Status

Version: 7.0

Personal portfolio project.

Independent project, not affiliated with LinkedIn.

---

Learning. Building. Improving.

## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### AI Post Generator
![AI Post Generator](screenshots/post-generator.png)

### AI Career Intelligence
![Career Intelligence](screenshots/career-intelligence.png)

### India Job Search
![India Job Search](screenshots/india-jobs.png)

### AI Job Match
![AI Job Match](screenshots/job-match.png)

### Resume & ATS Analyzer
![Resume Analyzer](screenshots/resume-analyzer.png)

### Application Tracker
![Application Tracker](screenshots/application-tracker.png)

### LinkedIn Post Publisher
![LinkedIn Publisher](screenshots/linkedin-publisher.png)

