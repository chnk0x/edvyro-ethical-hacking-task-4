# Remediation and retest

## Order

Fix the highest severity first, but look for **classes**: one missing check often appears in five routes. Fixing the
class (a helper used everywhere) is better than five patches.

## The loop for each finding

1. Run the proof test from Task 3: it fails. Save the output (`evidence/F-03-before.txt`).
2. Make the smallest fix that removes the cause. Commit it with the finding ID: `F-03: check record ownership in /api/users/:id`.
3. Run the proof test again (it passes) and **all** smoke tests: `npm test` (features still work). Save both outputs.
4. Search for siblings: the same pattern in other routes or templates. Fix them in the same commit or a linked one.
5. Record it in `report-workbook.xlsx`, Retest log: commit, test, before, after, result.

## When the smoke tests fail after a fix

You broke a feature. Typical examples: a role check that also blocks the admin; escaping that double-escapes; a
redirect rule that blocks `/notices/1`. Fix the fix; a security fix that breaks the product will be reverted.

## Changing password storage

The smoke tests create users with plain test passwords through `createApp({ data })`. If you hash passwords, hash them
when the app starts (and never store the plain value afterwards), so the smoke tests still pass.

## When you cannot fix something

Say why (time, design change needed, risk of breaking something), rate the remaining risk, and propose the next step.
"Accepted until the next release, because ..." is honest; silence is not.
