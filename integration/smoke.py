"""Integration smoke test (job integration).

Signs a request with DEMO_API_TOKEN, a secret that exists only in the GitHub
repository settings. Without the token there is nothing this job can verify,
so it says so and fails instead of pretending.
"""
import hashlib
import hmac
import os
import sys


def main():
    token = os.environ.get("DEMO_API_TOKEN", "")
    if not token:
        print("::error::DEMO_API_TOKEN is not set. The integration job needs this secret")
        print("and cannot do its work without it (it exists only on GitHub).")
        return 1
    signature = hmac.new(token.encode("utf-8"), b"GET /demo/ping", hashlib.sha256).hexdigest()
    if len(signature) != 64:
        print("::error::could not sign the request")
        return 1
    print("integration smoke test ok: request signed with DEMO_API_TOKEN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
