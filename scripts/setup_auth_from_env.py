#!/usr/bin/env python3
"""
Create storage_state.json from Google cookies provided via environment variables.

Usage:
    export GOOGLE_SID="your-SID-cookie-value"
    export GOOGLE_HSID="your-HSID-cookie-value"
    export GOOGLE_SSID="your-SSID-cookie-value"
    export GOOGLE_APISID="your-APISID-cookie-value"
    export GOOGLE_SAPISID="your-SAPISID-cookie-value"
    export GOOGLE_1PSID="your-__Secure-1PSID-cookie-value"
    export GOOGLE_3PSID="your-__Secure-3PSID-cookie-value"
    export GOOGLE_1PAPISID="your-__Secure-1PAPISID-cookie-value"
    export GOOGLE_3PAPISID="your-__Secure-3PAPISID-cookie-value"
    python scripts/setup_auth_from_env.py

How to get cookies:
  1. Open Chrome and go to https://notebooklm.google.com
  2. Open DevTools (F12) → Application tab → Cookies → https://notebooklm.google.com
  3. OR: DevTools → Console, paste:
       document.cookie.split(';').map(c=>c.trim()).join('\\n')
  4. Copy each cookie value to the corresponding env var above.
"""

import json
import os
import time
from pathlib import Path


def make_cookie(name: str, value: str, domain: str = ".google.com", secure: bool = False, path: str = "/") -> dict:
    return {
        "name": name,
        "value": value,
        "domain": domain,
        "path": path,
        "expires": int(time.time()) + 86400 * 365,
        "httpOnly": True,
        "secure": secure,
        "sameSite": "None",
    }


def main() -> None:
    env = os.environ

    required = {"GOOGLE_SID": "SID"}
    optional = {
        "GOOGLE_HSID": "HSID",
        "GOOGLE_SSID": "SSID",
        "GOOGLE_APISID": "APISID",
        "GOOGLE_SAPISID": "SAPISID",
        "GOOGLE_1PSID": "__Secure-1PSID",
        "GOOGLE_3PSID": "__Secure-3PSID",
        "GOOGLE_1PAPISID": "__Secure-1PAPISID",
        "GOOGLE_3PAPISID": "__Secure-3PAPISID",
        "GOOGLE_NID": "NID",
    }

    missing = [k for k in required if not env.get(k)]
    if missing:
        print(f"ERROR: Missing required env vars: {missing}")
        print(__doc__)
        raise SystemExit(1)

    cookies = []
    for env_key, cookie_name in {**required, **optional}.items():
        value = env.get(env_key, "").strip()
        if not value:
            continue
        secure = cookie_name.startswith("__Secure-")
        cookies.append(make_cookie(cookie_name, value, secure=secure))

    storage_state = {"cookies": cookies, "origins": []}

    # Determine storage path
    notebooklm_home = Path(env.get("NOTEBOOKLM_HOME", Path.home() / ".notebooklm"))
    profile = env.get("NOTEBOOKLM_PROFILE", "default")
    profile_dir = notebooklm_home / "profiles" / profile
    profile_dir.mkdir(parents=True, exist_ok=True)

    storage_path = profile_dir / "storage_state.json"
    storage_path.write_text(json.dumps(storage_state, indent=2))
    print(f"✓ storage_state.json written to: {storage_path}")
    print(f"  Cookies saved: {[c['name'] for c in cookies]}")
    print("\nNow run: notebooklm doctor   # to verify auth")
    print("Then run: python scripts/add_daily_sources.py")


if __name__ == "__main__":
    main()
