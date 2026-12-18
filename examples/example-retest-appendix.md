# Example: remediation and retest appendix (a different app)

| Finding | Fix (commit) | Retest method | Before | After | Result |
|---|---|---|---|---|---|
| SW-01 Readers can make themselves librarians (Critical) | `a41c9e2` copy only name and phone in PATCH /profile | Proof test `SW-01: role cannot be changed through the profile` + 14 smoke tests | Fail: role became librarian | Pass; smoke 14/14 | Fixed |
| SW-03 Other readers' reservations (High) | `7be0d13` ownership check in reservation queries (GET and DELETE) | `SW-03` proof test | Fail: 200 | Pass: 404; smoke 14/14 | Fixed |
| SW-07 Review text shown as HTML (High) | `c90f4aa` escape review text; also two other templates | `SW-07` proof test | Fail: marker bold | Pass: escaped; smoke 14/14 | Fixed |
| SW-09 No limit on failed logins (High) | `e1d2b77` lock account after 5 failures in 15 minutes | `SW-09` proof test; manual test with 21 attempts from one address over 21 accounts | Fail: 401 x 11 | Account lock works; per-address limit missing | Reduced |
| SW-12 Verbose errors (Medium) | not yet | `SW-12` proof test | Fail: stack trace | Fail | Unresolved: planned for 12 Dec |

**Residual risk:** SW-09 still allows slow guessing across many accounts from one address (Medium until fixed). SW-12
shows library versions to anyone who triggers an error (Medium).
