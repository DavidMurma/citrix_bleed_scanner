import requests


def fingerprint_netscaler(url):
    findings = []

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            verify=False
        )

        # Check headers
        for header, value in response.headers.items():
            if "citrix" in value.lower():
                findings.append(
                    f"Citrix indicator found in header: {header}"
                )

        # Check cookies
        for cookie in response.cookies:
            if cookie.name.startswith("NSC_"):
                findings.append(
                    f"NetScaler cookie detected: {cookie.name}"
                )

        return findings

    except Exception:
        return findings