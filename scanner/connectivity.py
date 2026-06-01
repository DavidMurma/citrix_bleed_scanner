import requests
from utils import http

def check_connectivity(url):
    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            verify=False
        )

        return {
            "reachable": True,
            "status_code": response.status_code,
            "final_url": response.url
        }

    except requests.exceptions.Timeout:
        return {
            "reachable": False,
            "error": "Connection timed out"
        }

    except requests.exceptions.ConnectionError:
        return {
            "reachable": False,
            "error": "Connection failed"
        }

    except Exception as e:
        return {
            "reachable": False,
            "error": str(e)
        }