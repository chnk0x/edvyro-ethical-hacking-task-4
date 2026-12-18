# EdVyro Ethical Hacking Virtual Internship – Task 4

## Project Overview

This repository contains my completed Task 4 ethical hacking assessment. It includes the penetration testing report, supporting evidence, remediation examples, and an intentionally vulnerable practice application.

## Project Structure

- `pentest-report.pdf` – Final penetration testing report
- `pentest-report.docx` – Editable report
- `report-workbook.xlsx` – Assessment findings workbook
- `practice-target/` – Practice application and remediation work
- `practice-target/evidence/` – Before-and-after testing evidence
- `scripts/` – Supporting scripts
- `templates/` – Report templates
- `guides/` – Supporting guides
- `examples/` – Example materials
- `checklist.md` – Task completion checklist
- `how-to-submit.md` – Submission instructions

## Testing and Retesting

- Smoke tests before remediation: 10/10 passed
- Smoke tests after remediation: 10/10 passed
- Focused remediation retests: 2/2 passed

## Remediation

Two remediation examples were implemented and tested:

1. Improved session cookie security flags.
2. Added path validation to prevent directory traversal in the tested file-reading route.

Some original findings remain unresolved or were not independently retested. Refer to the final report for verified results and residual risks.

## Tools and Technologies

- Kali Linux
- Node.js
- JavaScript
- Python
- Git and GitHub
- LibreOffice

## Disclaimer

This project was conducted in a controlled practice environment for educational purposes. Testing was limited to the intentionally vulnerable application included in this repository.
