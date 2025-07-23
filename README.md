# Smart Privilege Escalation Check

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Process Token Auditor is a security tool designed to scan a mocked process list (representing `ps` output) and identify applications running as `root` (UID 0) that normally shouldn't be (e.g., `nginx`, `node`, `tomcat`). It flags these misconfigurations and uses OpenAI to generate an actionable hardening plan enforcing the Principle of Least Privilege.

## Features
- **Process Parsing:** Parses JSON representing running system processes.
- **Rule Engine:** Compares running processes against a blacklist of applications that should not run as root.
- **AI Assessment:** Generates an explanation of the security risk and step-by-step remediation commands.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the auditor against a mock process JSON file:
```bash
python src/process_auditor.py --processes mock_ps.json
```
