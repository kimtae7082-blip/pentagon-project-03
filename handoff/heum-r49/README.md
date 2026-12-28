# R49 technical handoff / R19 internal-review tools
2026-12-28 KST · DATA & NEWS CONTENT handoff to DEVELOPMENT.

This branch is additive only. It does not modify the existing synthetic runtime, web routes, team source code, or deployment. It is not approval to publish a dataset or run production. The owner is requested to review and integrate only the appropriate pieces.

## Files
- review_adapter.mjs: opt-in and SHA-pinned, offline internal review reader for the existing R18 package (9 tables, 160 rows). No network or synthetic fallback.
- test_adapter.mjs: positive/negative adapter checks.
- verify_review.py: Python 3.10+ offline byte and profile gate.
- verify_r45.py: R49 candidate comparison script; optional internal ZIP inputs, PyMuPDF required.

The internal R18 JSON, raw rows, private ledger, Drive URLs, article/PDF binaries, and media are deliberately not copied into this public repository. Obtain the existing approved team-internal R18/R19 packages and new R49 delta handoff from the team's shared Drive, folder 03 web/server/deployment. The R49 candidate is not a public-release approval.

## Execution (PowerShell from this directory)
```powershell
node .\test_adapter.mjs "C:\review\R18_INTERNAL_REVIEW.json"
python -O .\verify_review.py "C:\review\R18_INTERNAL_REVIEW.json"
python .\verify_r45.py "C:\review\R49.zip" "C:\review\R48_Web.zip"
````
Use the last command only with the complete original ZIPs, not the delta-only handoff. R19 adapter checks previously passed 27/27 in Node 24 and the Python gate accepted the pinned input and rejected five error cases in Python 3.12. Windows/Python 3.10 execution of these two tools was not independently observed. R49 candidate CRC 6/6 and R48 web trio byte match; local verification does not prove live deployment.

## Integration gate
- Keep synthetic and internal review routes isolated. Reject altered bytes and any runtime/publication flag escalation. No automatic deployment.
- Integrate article HTML and its relative PDF/journal links from the team-internal delta. Do not overwrite team source code or promote unapproved data.
- Verify deployed version/URL, independently test PC and mobile: 54 total, 34 within budget, 22 both conditions, 29 menu only, reset 54, article text, article PDF, 12-page journal PDF. Record actual results and response version/hash. Existing saved BI check 160/160 is not live-web evidence.
- Distinguish unknown from excluded and no reviews (null) from a genuine 0% rate. Do not call candidate app records approved full games.
- Keep external material rights, final eligibility, and publication authorization separate; review required before merging. No private links or raw data are included here.
