
import os
import secrets
import requests

from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET")

REDIRECT_URI = "http://localhost:8765/callback"

AUTH_URL = "https://www.linkedin.com/oauth/v2/authorization"
TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken"
PROFILE_URL = "https://api.linkedin.com/v2/userinfo"


def generate_state():
    return secrets.token_urlsafe(32)


def get_login_url(state):

    if not CLIENT_ID or not CLIENT_SECRET:
        raise RuntimeError("LinkedIn credentials missing.")

    params = {
        "response_type": "code",
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "state": state,
        "scope": "openid profile w_member_social"
    }

    return AUTH_URL + "?" + urlencode(params)


def get_access_token(code):

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }

    response = requests.post(
        TOKEN_URL,
        data=data,
        timeout=30
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"LinkedIn authentication failed: {response.status_code}"
        )

    return response.json()


def get_linkedin_profile(access_token):

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = requests.get(
        PROFILE_URL,
        headers=headers,
        timeout=30
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Profile retrieval failed: {response.status_code}"
        )

    return response.json()
