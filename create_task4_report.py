from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path.cwd()
TEMPLATE = ROOT / "templates/pentest-report-template.docx"
SOURCE = Path.home() / "Desktop/task 03/edvyro-ethical-hacking-task-3/findings-workbook.xlsx"
OUTPUT = ROOT / "pentest-report.docx"

src = load_workbook(SOURCE, data_only=True)
ws = src["Findings"]

findings = []
for r in range(4, 21):
    values = [ws.cell(r, c).value for c in range(1, 17)]
    if values[0]:
        findings.append(values)

doc = Document(TEMPLATE)

# Remove template guidance and blank placeholders while retaining page setup.
body = doc._element.body
for child in list(body):
    if child.tag.endswith("}sectPr"):
        continue
    body.remove(child)

section = doc.sections[0]
section.top_margin = Inches(0.65)
section.bottom_margin = Inches(0.65)
section.left_margin = Inches(0.75)
section.right_margin = Inches(0.75)

styles = doc.styles
styles["Normal"].font.name = "Arial"
styles["Normal"].font.size = Pt(9)
styles["Normal"].paragraph_format.space_after = Pt(4)

for name in ["Heading 1", "Heading 2"]:
    styles[name].font.name = "Arial"
    styles[name].font.color.rgb = RGBColor(31, 78, 121)

def heading(text, level=1):
    doc.add_heading(text, level=level)

def para(text="", bold_prefix=None):
    p = doc.add_paragraph()
    if bold_prefix and text.startswith(bold_prefix):
        p.add_run(bold_prefix).bold = True
        p.add_run(text[len(bold_prefix):])
    else:
        p.add_run(text)
    return p

def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, value in enumerate(headers):
        t.rows[0].cells[i].text = str(value)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    return t

# Cover and document control
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("PENETRATION TEST REPORT")
run.bold = True
run.font.size = Pt(22)
run.font.color.rgb = RGBColor(31, 78, 121)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Vidyanta Notice Board – Authorized Practice Target").font.size = Pt(13)

heading("Document control")
table(
    ["Item", "Entry"],
    [
        ["Version and date", "Version 1.0 – 18 December 2026"],
        ["Tester", "Student security tester"],
        ["Status", "Final training report"],
        ["Classification", "Sanitized training report – fictional data only"],
        ["Target version", "Task 4 practice target, baseline commit 937c15b"],
        ["Latest tested commit", "2786553"],
    ],
)

heading("1. Executive summary")
para(
    "An authorized security assessment and remediation exercise was conducted against "
    "the fictional Vidyanta Notice Board application running in an isolated local lab. "
    "The assessment used the 17 findings recorded during Task 3 as the inherited findings "
    "register, with two focused Task 4 example retests performed on 18 December 2026."
)
para(
    "The inherited register contains 3 Critical, 6 High and 8 Medium findings. "
    "The most serious risks relate to forged sessions, privilege escalation and "
    "unauthorized access to administrative exports."
)
para(
    "The Task 4 session-cookie test now confirms the HttpOnly attribute, reducing one "
    "part of the original session-cookie weakness. The file traversal example test now "
    "rejects the tested ../ traversal request. The application smoke suite passes 10/10 "
    "tests and the two example retests pass 2/2."
)
para(
    "These results do not demonstrate that all original findings have been resolved. "
    "Fifteen inherited findings were not retested in Task 4. The session implementation "
    "still requires stronger server-side session handling, and symlink-based file access "
    "was not independently tested. The application should not be approved for production "
    "until the remaining Critical and High findings are addressed and independently retested."
)

heading("2. Scope and rules of engagement")
para("Target: Vidyanta Notice Board, a fictional EdVyro practice application.")
para("Scope: local application source under practice-target/ and its localhost-only test environment.")
para("Address and port: loopback only, using the application's configured local test port (4871).")
para("Allowed activities: source review, local route testing, harmless proof tests, remediation, and regression testing.")
para("Excluded: external hosts, public systems, real personal data, production accounts, denial-of-service testing and destructive testing.")
para("All testing was limited to the supplied practice target. No third-party system was intentionally accessed.")

heading("3. Methodology")
table(
    ["Phase", "Activities", "Date"],
    [
        ["Planning", "Reviewed task instructions, local scope and rules of engagement.", "18 Dec 2026"],
        ["Reconnaissance", "Reviewed application routes, source files and test structure.", "18 Dec 2026"],
        ["Testing", "Ran supplied smoke tests and focused example retests.", "18 Dec 2026"],
        ["Remediation", "Updated session cookie attributes and constrained file paths.", "18 Dec 2026"],
        ["Verification", "Ran focused retests and the full smoke test suite.", "18 Dec 2026"],
        ["Reporting", "Prepared findings register, remediation log and report.", "18 Dec 2026"],
    ],
)

heading("4. Risk rating method")
para(
    "The inherited Task 3 ratings use likelihood multiplied by impact, each scored from "
    "1 to 5. Critical = 20–25; High = 12–16; Medium = 6–10; Low = 1–5. These are the "
    "original recorded ratings and were not independently rescored during Task 4."
)

heading("5. Findings summary")
ordered = sorted(
    findings,
    key=lambda x: {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}.get(x[8], 4)
)
summary_rows = []
for f in ordered:
    fid, title, owasp, area, route = f[:5]
    status = "Not retested"
    if fid == "F-04":
        status = "Reduced – HttpOnly verified"
    elif fid == "F-12":
        status = "Traversal test passed; symlink limitation"
    summary_rows.append([fid, title, f[8], status])
table(["ID", "Finding", "Severity", "Task 4 status"], summary_rows)

heading("6. Detailed findings")
for f in ordered:
    fid, title, owasp, area, route, likelihood, impact, score, severity, why, proof, business, cause, fix, test, original_status = f

    status = "Not retested in Task 4"
    if fid == "F-04":
        status = (
            "Reduced. RT-example-1 passed and verified HttpOnly. "
            "SameSite and server-side expiry were not verified by this test."
        )
    elif fid == "F-12":
        status = (
            "The tested ../ traversal was rejected by RT-example-2. "
            "No upload or symlink creation logic was found in the reviewed source. "
            "Symlink-based access was not independently tested."
        )

    heading(f"{fid} – {title} [{severity}]", 2)
    para(f"OWASP: {owasp} | Area: {area} | Affected route/file: {route}")
    para(f"Original rating: likelihood {likelihood}/5 × impact {impact}/5 = {score} ({severity}).")
    para(f"Observed condition: {why}")
    para(f"Minimal original proof: {proof}")
    para(f"Business impact: {business}")
    para(f"Root cause: {cause}")
    para(f"Recommended remediation: {fix}")
    para(f"Original proof test reference: {test}")
    para(f"Task 4 retest status: {status}")

heading("7. Remediation and retest appendix")
table(
    ["Finding", "Commit", "Retest method", "Before", "After", "Result"],
    [
        [
            "F-04 (partial)",
            "9ae750e",
            "RT-example-1 – verify HttpOnly on login cookie",
            "FAIL",
            "PASS",
            "Reduced only; SameSite and expiry remain unverified",
        ],
        [
            "F-12 (tested traversal case)",
            "2786553",
            "RT-example-2 – request ../package.json through /files",
            "FAIL",
            "PASS",
            "Traversal case fixed; symlink protection not independently tested",
        ],
    ],
)
para("Regression testing after remediation: npm test – 10 passed, 0 failed.")
para("Focused example retesting: npm run retest – 2 passed, 0 failed.")
para("Evidence files: practice-target/evidence/retest-before.txt, retest-after.txt, smoke-before.txt and smoke-after.txt.")

heading("8. Residual risk and recommendations")
para(
    "The three inherited Critical findings (F-05, F-07 and F-08) remain unverified in "
    "Task 4 and must be treated as open risks. They concern forgeable sessions, access "
    "to administrative exports and role escalation through mass assignment."
)
para(
    "The remaining High findings also require remediation and retesting. Prioritize "
    "server-side session validation, authorization checks on administrative and "
    "object-level routes, strict input allowlists, safe URL scheme validation, CORS "
    "allowlisting and removal or restriction of debug information."
)
para(
    "For F-04, replace client-controlled identity data with random opaque session IDs "
    "validated server-side, set appropriate cookie attributes and enforce server-side "
    "session expiry. For F-12, consider filesystem real-path validation and safe file "
    "handling if upload or symlink functionality is introduced."
)
para(
    "The current smoke tests demonstrate that the tested normal application flows "
    "still work. They do not prove the absence of other vulnerabilities. A production "
    "release decision requires remediation and independent retesting of all Critical "
    "and High findings, followed by review of Medium findings."
)

heading("9. Appendix: tools, versions and evidence")
table(
    ["Tool", "Version / use"],
    [
        ["Node.js", "v24.22.2 – application runtime and tests"],
        ["npm", "12.2.2 – test scripts"],
        ["Python", "3.14.7 – workbook and report preparation"],
        ["Git", "2.53.0 – source control"],
        ["LibreOffice", "26.8.3.1 – PDF export"],
        ["Automated smoke tests", "10 passed, 0 failed"],
        ["Focused retests", "2 passed, 0 failed"],
    ],
)
para("Evidence index:")
for item in [
    "practice-target/evidence/smoke-before.txt",
    "practice-target/evidence/smoke-after.txt",
    "practice-target/evidence/retest-before.txt",
    "practice-target/evidence/retest-after.txt",
]:
    para(item)

para("Git commits reviewed:")
para("937c15b – TASK4: add original practice target baseline")
para("9ae750e – RT-example-1: secure session cookie flags")
para("2786553 – RT-example-2: prevent upload path traversal")

doc.save(OUTPUT)
print(f"Created {OUTPUT}")
