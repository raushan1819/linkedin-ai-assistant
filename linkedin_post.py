
import requests

POST_URL = "https://api.linkedin.com/v2/ugcPosts"


def publish_linkedin_post(access_token, member_id, content):

    content = content.strip()

    if not access_token or not member_id:
        raise ValueError("LinkedIn account not connected.")

    if not content:
        raise ValueError("Post cannot be empty.")

    if len(content) > 3000:
        raise ValueError("Post exceeds 3000 characters.")

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }

    payload = {
        "author": f"urn:li:person:{member_id}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": content
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }

    try:
        response = requests.post(
            POST_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

    except requests.RequestException:
        raise RuntimeError(
            "Connection interrupted. Check LinkedIn before retrying."
        ) from None

    if response.status_code == 201:
        return {
            "success": True,
            "post_id": response.headers.get("X-RestLi-Id", "")
        }

    if response.status_code == 401:
        raise RuntimeError("Reconnect your LinkedIn account.")

    if response.status_code == 403:
        raise RuntimeError("LinkedIn posting permission denied.")

    raise RuntimeError(
        f"Publishing failed: HTTP {response.status_code}"
    )
