import argparse

from scanner.vulnerability import check_vulnerability
from scanner.version import discover_version
from scanner.detection import calculate_confidence

from utils.banner import show_banner
from scanner.target import validate_target
from scanner.connectivity import check_connectivity
from scanner.fingerprint import fingerprint_netscaler

from utils.colors import success, error, warning, info

VERSION = "1.0"


def main():
    show_banner()

    parser = argparse.ArgumentParser(
        description="Citrix Bleed Scanner (CVE-2023-4966)"
    )

    parser.add_argument(
        "-u",
        "--url",
        required=True,
        help="Target URL"
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"Citrix Bleed Scanner {VERSION}"
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Save results to JSON file",
        default=None
    )

    args = parser.parse_args()

    try:
        target = validate_target(args.url)

        print(success(f"Target: {target}"))

        # -------------------------
        # CONNECTIVITY CHECK
        # -------------------------
        connectivity_result = check_connectivity(target)

        fingerprint_found = False
        version_found = False
        vulnerable = False

        if connectivity_result["reachable"]:

            print(success("Target is reachable"))
            print(info(f"Status Code: {connectivity_result['status_code']}"))
            print(info(f"Final URL: {connectivity_result['final_url']}"))

            # -------------------------
            # FINGERPRINTING
            # -------------------------
            print("\n" + info("Fingerprinting target..."))

            findings = fingerprint_netscaler(target)
            fingerprint_found = len(findings) > 0

            if findings:
                print(success("Possible NetScaler indicators found:"))

                for finding in findings:
                    print(f"    {warning(finding)}")
            else:
                print(error("No obvious NetScaler indicators found"))

            # -------------------------
            # VERSION DISCOVERY
            # -------------------------
            print("\n" + info("Attempting version discovery..."))

            version_info = discover_version(target)
            version_found = version_info["found"]

            vuln_result = {"vulnerable": False}

            if version_info["found"]:

                print(success("Version information discovered"))
                print(info(f"Version: {version_info['version']}"))
                print(info(f"Source: {version_info['source']}"))

                print("\n" + info("Checking vulnerability status..."))

                vuln_result = check_vulnerability(
                    version_info["version"]
                )

                vulnerable = vuln_result["vulnerable"]

                if vuln_result["vulnerable"]:
                    print(
                        error(f"Potentially Vulnerable to {vuln_result['cve']}")
                    )
                    print(
                        warning(f"Severity: {vuln_result['severity']}")
                    )
                else:
                    print(success("Version not in vulnerable database"))

            else:
                print(error("Version information not exposed"))

            # -------------------------
            # CONFIDENCE SCORE
            # -------------------------
            confidence = calculate_confidence(
                fingerprint_found,
                version_found,
                vulnerable
            )

            print("\n" + "=" * 35)
            print("        SCAN SUMMARY")
            print("=" * 35)

            print(info(f"Fingerprint Found: {fingerprint_found}"))
            print(info(f"Version Found: {version_found}"))
            print(info(f"Vulnerable: {vulnerable}"))
            print(info(f"Confidence Level: {confidence}"))
            print("=" * 35)

            # -------------------------
            # REPORT DATA
            # -------------------------
            report_data = {
                "target": target,
                "reachable": connectivity_result["reachable"],
                "status_code": connectivity_result["status_code"],
                "final_url": connectivity_result["final_url"],
                "fingerprint_found": fingerprint_found,
                "version_found": version_found,
                "vulnerable": vulnerable,
                "confidence": confidence
            }

            # -------------------------
            # SAVE REPORT
            # -------------------------
            if args.output:
                from scanner.report import generate_report

                file_path = generate_report(report_data, args.output)
                print(success(f"Report saved to: {file_path}"))

        else:
            print(error(connectivity_result["error"]))

    except ValueError as e:
        print(error(f"Validation Error: {e}"))


if __name__ == "__main__":
    main()