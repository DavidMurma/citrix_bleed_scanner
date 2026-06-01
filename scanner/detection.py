def calculate_confidence(
    fingerprint_found,
    version_found,
    vulnerable
):

    if fingerprint_found and version_found and vulnerable:
        return "HIGH"

    if fingerprint_found:
        return "MEDIUM"

    return "LOW"