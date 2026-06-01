import json
from datetime import datetime


def generate_report(data, output_file="report.json"):
    report = {
        "timestamp": datetime.utcnow().isoformat(),
        "target": data.get("target"),
        "reachable": data.get("reachable"),
        "status_code": data.get("status_code"),
        "final_url": data.get("final_url"),
        "netscaler_detected": data.get("fingerprint_found"),
        "version_found": data.get("version_found"),
        "vulnerable": data.get("vulnerable"),
        "confidence": data.get("confidence"),
    }

    with open(output_file, "w") as f:
        json.dump(report, f, indent=4)

    return output_file