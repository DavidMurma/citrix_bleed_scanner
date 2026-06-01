import re
import requests


def discover_version(url):
    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            verify=False
        )

        version = None

        # Search headers
        for header, value in response.headers.items():
            match = re.search(
                r'(\d+\.\d+[-.]\d+\.\d+)',
                value
            )

            if match:
                version = match.group(1)
                return {
                    "found": True,
                    "source": f"Header: {header}",
                    "version": version
                }

        # Search page content
        match = re.search(
            r'(\d+\.\d+[-.]\d+\.\d+)',
            response.text
        )

        if match:
            version = match.group(1)

            return {
                "found": True,
                "source": "Page Content",
                "version": version
            }

        return {
            "found": False
        }

    except Exception:
        return {
            "found": False
        }