
import hmac
import time
import webbrowser

from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from linkedin_auth import (
    generate_state,
    get_login_url,
    get_access_token,
    get_linkedin_profile
)


def connect_linkedin():

    state = generate_state()
    result = {}

    class CallbackHandler(BaseHTTPRequestHandler):

        def log_message(self, format, *args):
            pass

        def do_GET(self):

            parsed = urlparse(self.path)

            if parsed.path != "/callback":
                self.send_error(404)
                return

            params = parse_qs(parsed.query)

            received_state = params.get("state", [""])[0]

            if not hmac.compare_digest(received_state, state):
                self.send_error(400, "Invalid security state")
                return

            if "error" in params:
                result["error"] = "LinkedIn authorization denied."

            elif "code" in params:
                result["code"] = params["code"][0]

            else:
                result["error"] = "Authorization code missing."

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()

            self.wfile.write(
                b"<h2>Authorization response received.</h2>"
                b"<p>Return to your AI Assistant.</p>"
            )

    server = HTTPServer(
        ("127.0.0.1", 8765),
        CallbackHandler
    )

    server.timeout = 1

    try:
        webbrowser.open(get_login_url(state))

        deadline = time.monotonic() + 180

        while not result and time.monotonic() < deadline:
            server.handle_request()

    finally:
        server.server_close()

    if "error" in result:
        raise RuntimeError(result["error"])

    if "code" not in result:
        raise RuntimeError("LinkedIn login timed out.")

    token_data = get_access_token(result["code"])

    access_token = token_data["access_token"]

    profile = get_linkedin_profile(access_token)

    return token_data, profile
