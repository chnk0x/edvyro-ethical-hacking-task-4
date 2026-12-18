# Example: executive summary (a different app)

**Shelfwise library app: penetration test, 2 to 9 December 2026 (training example)**

The Shelfwise reservation app was tested in an isolated lab copy between 2 and 9 December 2026, before the library opens
it to all 3,000 readers. We found nine weaknesses: one Critical, three High, four Medium and one Low. The most serious
allowed any reader to give themselves librarian rights by adding one field to a profile update, after which they could
waive fines and see every reader's borrowing history. That issue and two of the High findings are now fixed and verified
by automated tests; the third High finding (no limit on login attempts) is reduced but needs a lockout per network
address before launch. We recommend fixing the remaining High finding and two Medium findings before launch (about three
days of work) and accepting the Low finding until the next release.
