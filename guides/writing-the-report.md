# Writing the penetration test report

A report is the only part of a test most people will ever see. It has to work for two readers: the principal, who decides
what to fund and fix, and the developer, who has to reproduce and fix each finding.

## Structure

1. Document control: version, date, tester, status, classification.
2. Executive summary (half a page, no jargon).
3. Scope and rules of engagement.
4. Methodology: phases and dates.
5. Risk rating method.
6. Findings summary table.
7. Detailed findings.
8. Remediation and retest appendix.
9. Residual risk and recommendations.
10. Appendix: tools, versions, evidence index.

## The executive summary in five sentences

1. What was tested, when, and why.
2. The overall picture: "The notice board had N findings: X Critical, Y High ..."
3. The worst risk in plain words: who could do what to whom.
4. What has been fixed and verified, and what has not.
5. The decision or action needed now.

Write it last. Never put a tool name or a CVE in it.

## A finding that developers can use

- **Title** that says what and so-what: "Students can change their own role to admin", not "Mass assignment".
- **Steps to reproduce** that work on a fresh copy of the lab, with lab accounts.
- **Evidence** that is minimal and redacted.
- **Root cause** in the code (file and function), not just the symptom.
- **Recommendation** specific enough to act on: "copy only `name` and `phone` from the request body", not "validate input".

## Retest statuses

| Status | Meaning | Evidence |
|---|---|---|
| Fixed | The proof test passes, the smoke tests pass, and the sibling places are fixed too | Before (fail) and after (pass) outputs, commit |
| Reduced | The risk is lower but not gone (for example a limit added, but no lockout per address) | What is left and why |
| Unresolved | Not fixed yet, or the fix did not work | The reason and the plan |

## Tone

Facts, not drama. "The log shows", "we assume ... because", "we did not test". Thank nobody, blame nobody, and never
call a finding "minor" because it was easy to fix.
