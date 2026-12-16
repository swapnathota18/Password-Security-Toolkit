
import hashlib
import requests


API_URL = "https://api.pwnedpasswords.com/range/"


def check_password_breach(password):

    if not password:
        raise ValueError("Password cannot be empty.")

    # Generate SHA-1 hash locally
    sha1_hash = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    # Split hash into prefix and suffix
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    headers = {
        "User-Agent": "Password-Security-Toolkit",
        "Add-Padding": "true"
    }

    try:
        response = requests.get(
            API_URL + prefix,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        for line in response.text.splitlines():

            hash_suffix, count = line.split(":")

            if hash_suffix.upper() == suffix:
                return {
                    "breached": True,
                    "exposure_count": int(count)
                }

        return {
            "breached": False,
            "exposure_count": 0
        }

    except requests.RequestException:
        raise ConnectionError(
            "Unable to connect to breach checking service."
        )
