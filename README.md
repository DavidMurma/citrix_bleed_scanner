# Citrix Bleed Scanner (CVE-2023-4966)

A Python-based CLI security tool for detecting potential exposure to **Citrix NetScaler vulnerability (CVE-2023-4966)**.

---

## ⚠️ Disclaimer
This tool is for **educational and authorized security testing only**. Do not use against systems you do not own or have permission to test.

---

## 🔥 Features

- URL validation
- Target connectivity check
- NetScaler fingerprinting
- Version discovery
- Vulnerability detection (CVE-2023-4966)
- Confidence scoring system
- JSON report generation
- Colored CLI output

---

## 📦 Installation

```bash
git clone https://github.com/yourname/citrix_scanner.git
cd citrix_scanner

python -m venv venv

# Linux / Mac
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt