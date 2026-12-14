## ⚙️ Installation

### Prerequisites

- Windows 10 or Windows 11
- Python 3.13
- Git
- Required API credentials

### 1. Clone the repository

```bash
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

Add your own API credentials to the local `.env` file.

Never share or commit your API credentials.

For LinkedIn integration, configure the following
authorized redirect URL in your LinkedIn Developer App:

`http://localhost:8765/callback`

### 5. Launch the desktop application

```powershell
python desktop_app.py
```

### 6. Alternative browser mode

```powershell
python -m streamlit run app.py --server.address 127.0.0.1
```
