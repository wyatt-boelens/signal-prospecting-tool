# Signal Tool Spec (template, v1.1)

Rules file for a signal-based prospecting tool run by Claude with Apollo, Gmail and Google Sheets. Replace everything in [brackets] with your own details. Facts that change as your company grows (claims, customer proof, revenue thresholds, team) live in the Sheet so they can be updated in one cell. The rules here change rarely and only by the Admin.

## Where everything lives

| What | Where | Who changes it |
|---|---|---|
| Rules | This file, in a Claude Project | Admin only |
| Data and facts | Google Sheet built from `template/Signal_Log_Template.xlsx` | See tabs below |
| Contacts reached | Apollo contacts list [e.g. "Signal Tool - Touched"] | Tool, after the send is confirmed in the rep's Gmail Sent folder |

Sheet tabs:
- **Start Here:** onboarding, weekly routine, copy-paste prompts.
- **Log:** one row per signal hit. Tool fills A-N, P (Apollo task created), Q (date sent, after confirming the send in the rep's Gmail Sent folder) and W (Rep). Rep fills O (approve) and R-U (results). Days old (H), Stage (M) and X-Z (signal, mapped angle, freshness check from the Signals tab) calculate themselves.
- **Signals:** the signal library. Admin only.
- **Scoreboard:** per-signal counts, positive rate, status; kill rule; stage thresholds.
- **Claims:** approved claim wording. The tool uses only rows with Status = Confirmed.
- **Peer Proof:** customers with revenue and stage. The tool names a customer only if OK to cite = Y.
- **Reps:** who runs the tool, their sending inbox, role and segment.

## Purpose

Find the moment an account is most likely to say yes, prove it with a dated public source, route it to the person who can act, and hand the rep a short list to approve before anything is sent. Timing on top of fit, never instead of it.

## The loop

1. **Detect** (weekly, per rep): run each Active signal's detection method across the universe, event-first.
2. **Verify:** pass every hard stop H1-H10. Fail one = drop.
3. **Log:** one row per hit (A-N, W = rep). Max 10 rows per rep per run.
4. **Approve:** the rep sets column O to Y or N. Nothing moves without Y.
5. **Act:** for each Y, create an Apollo task for that rep (opener from column N) and fill P. The rep sends from their own inbox.
6. **Confirm send:** check the rep's Gmail Sent folder for each task. For every send found, fill Q with the send date, then add the contact to the touched list. A task the rep skips or never sends stays off the touched list and has no Q date, so cooldown and exclusion rules never block an account nobody contacted.
7. **Measure** (14 days after send): read the reply text in the rep's Gmail, set R (reply type) and S (meeting). Later T (won) and U (live).
8. **Learn** (monthly, Admin): read the Scoreboard. Promote Proven signals, cut or rework dead ones, add Learnings, log the change in the Changelog.

## Roles

- **Admin:** owns this file, the Signals, Claims, Peer Proof and Reps tabs, and the Scoreboard inputs. Approves new signals. Reviews a new rep's first run.
- **Rep:** runs the weekly routine for their own rows, approves their own rows, sends from their own inbox, logs their own results. Claude fills the send date after confirming the send. Suggests rule changes to the Admin.

## Multi-rep rules

- Every Log row carries the rep's name in W. A rep only approves and acts on their own rows.
- Cooldowns and exclusions apply across all reps.
- Only log accounts in the rep's segment (Reps tab; "All" = any account).
- First rep to log an account owns it: if another rep has a Log row for the account, skip it and tell the Admin.

## Universe

[Your Apollo account list of qualified accounts]. Add any must-have fit criteria here (e.g. "has a recurring subscription", "has an affiliate program") and confirm them at verification.

## Hard stops (any fail = drop the row)

- **H1 Evidence:** original source URL + original publish date, inside the signal's freshness window. No URL or date = no signal.
- **H2 Exclusions:** drop current customers, open deals, do-not-contact, closed-won, unsubscribed, bounced. Match on domain AND name aliases (duplicates, rebrands). A current-customer signal becomes an account-management note, never outreach.
- **H3 Contact history:** skip if (a) the contact ever said no; (b) said "not now" (schedule for their date instead); (c) any rep touched the contact or account in the last 30 days; (d) the contact has been in 5+ sequences; (e) the company had distress news (layoffs, lawsuit, shutdown) in the last 90 days.
- **H4 Volume:** one contact per account per run; 60-day cooldown per account across all reps' Log rows; max 10 rows per rep per run; paid Apollo calls need the rep's confirmation and stop at [10] credits per run.
- **H5 Human approval:** never send, enroll in a sequence or edit a sequence. Only create tasks after the rep marks Y. [Change this if you allow enrollment after approval.]
- **H6 Truth:** copy uses only the logged fact, the signal's mapped angle, Claims rows with Status = Confirmed, and Peer Proof customers with OK to cite = Y. No invented quotes, numbers or customer names.
- **H7 Routing:** the contact's persona must be in the signal's allowed personas. Verify the person still works there. Fallback: if the seat is open or nobody matches, route to the department head who owns that function (founder/CEO at under ~50 people). The fallback person must own the function the signal is about, and the copy keeps the signal's angle.
- **H8 Sources:** public sources only. Never work around a login, paywall or blocked site. Verify the company by its domain.
- **H9 Compliance:** flag EU/UK contacts for the rep's review before logging. No legal commentary in copy.
- **H10 Measurement:** judge replies from the reply text. Apollo "replied" includes bounces and auto-replies; opens are unreliable (Apple privacy).

## Copy rules

- **C1:** never name a timing-only signal in copy (funding, price increases, layoffs, departures, lawsuits, regulation, ad spend). Use them only to decide when.
- **C2:** house style: [e.g. 1-3 word subject, one question as the CTA, no links in a cold email].
- **C3:** numbers in claims always come from the Claims tab at run time.

## Signals

The signal library lives in the Signals tab (one copy only). Only signals with Active = Y are run. Every signal is a Hypothesis until the Scoreboard says Proven (5%+ positive after 30+ sent, adjustable). 0 positive after 30 sent = Cut or rework.

Detection notes for the starter signals:
- **Job change (S02):** Apollo contacts search with "job changed" on. There's no date filter, so run one search per persona keyword and keep only events in the last 90 days into a fit account. A new email usually needs enrichment (1 credit).
- **Program launch / partnership (S03, S04):** set up Google Alerts (at most once a day, news + blogs + web) delivered to a Gmail label the tool reads, plus per-account alerts for your top-tier accounts. Verify each hit on the company's own site.
- **Role posted (S06):** one Apollo company search (1 credit) on your universe list + job titles + posted in the last 45 days. Confirm every posting on a job board; Apollo also matches unrelated roles that share a keyword.
- **Proof it's applied:** Log columns X-Z pull the signal name, mapped angle and freshness check for every row. "NOT IN LIBRARY" or "NO: STALE" = the row fails H1.

## Stages

Size the business unit you're selling to, not its parent. Revenue source order: Apollo, filings, credible web source. Nothing reliable = Unknown (size-neutral copy, no customer logos). Thresholds live on the Scoreboard tab. Persona decides who is contacted; stage only shapes emphasis and which customers are cited (closest revenue first).

## Persona routing

Step 1: who owns the function the signal is about? Step 2: if nobody, the department head (H7 fallback). Title keywords:
- [Persona A]: [keywords]
- [Persona B]: [keywords]
- Exec: founder/CEO/owner at under ~50 people
- Exclude: [titles that look similar but aren't buyers]

## Measurement

- **Baseline:** [your positive replies ÷ contacts emailed, over the last ~90 days]. Set it on the Scoreboard.
- **Kill rule (all signals combined):** at 60 sent you need 3+ positive. 1-2 = extend to 120 (need 6+). 0 = stop and rework. The Scoreboard computes this.
- **Sender:** each rep sends from their own inbox and logs their own replies. Test sender differences before blaming a signal.
- **Deliverability:** check domain and inbox health before scaling volume.

## Weekly run checklist

1. Read this file, then the Signals, Scoreboard, Claims, Peer Proof and Reps tabs.
2. Identify the rep and their segment.
3. Run the Active signals' detection methods. Ask before any paid Apollo call.
4. Verify each hit against H1-H10; drop failures.
5. Stage, route, draft the opener (mapped angle + Confirmed claims + citable customers; C1-C3).
6. Append rows to the Log (max 10) with the rep in W. Check X-Z. Show the rep the short list.
7. After approval: Apollo tasks and column P.
8. Confirm sends: for the rep's rows with P filled and Q empty, check the rep's Gmail Sent folder. For each send found, fill Q, then add the contact to the touched list. Leave unsent rows alone.
9. For the rep's rows sent 14+ days ago with no result: fill R/S from the reply text.

## Handoff to a new rep

1. Admin adds the rep to the Reps tab and shares the Sheet with edit access.
2. The rep needs a company Google account, an Apollo seat, and Claude with Apollo, Gmail, Google Sheets and Google Drive connected.
3. The rep needs this rules file in their Claude Project. The Admin's copy is the master.
4. The Admin reviews the rep's first short list before they approve alone.

## Changelog

- v1.0: public template.
- v1.1: a contact joins the touched list only after Claude confirms the send in the rep's Gmail Sent folder. Claude fills the send date (Q) at the same time.

## Learnings

[Add dated lines after each monthly review.]
