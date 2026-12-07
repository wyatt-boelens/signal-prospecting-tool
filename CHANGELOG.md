# Changelog

## v1.1 (2026-12-07)

- A contact joins the touched list only after Claude confirms the send in the rep's Gmail Sent folder, instead of when the Apollo task is created. Claude fills the send date (column Q) at the same time, so reps no longer fill it.
- A task the rep skips or never sends stays off the touched list and has no send date.
- Why: adding contacts at task creation let the 30-day contact rule and the account cooldown block accounts that were never actually contacted.
- Updated SPEC.md (new Confirm send step in the loop and the weekly checklist), the Sheet template (Start Here routine and the Log's column Q header), prompts/weekly-run.md (new confirm-sends prompt) and README.md.

## v1.0 (2026-11-08)

- First public template: rules (SPEC.md), Google Sheet template with Log, Signals, Scoreboard, Claims, Peer Proof, Reps and Start Here tabs, and run/results prompts.
- Built on lessons from an internal dry run: persona-keyword scans for job changes, Google Alerts for launches and partnerships, confirming job postings, and a department-head fallback when the target seat is open.
