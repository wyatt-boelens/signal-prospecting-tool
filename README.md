# Signal Prospecting Tool

A signal-based (trigger-based) outbound prospecting system run by Claude, using Apollo for data and a Google Sheet as the system of record. It finds the moment an account is most likely to say yes, proves it with a dated public source, routes it to the person who can act, and hands a rep a short list to approve before anything is sent.

Current version: **v1.1** (see [CHANGELOG.md](CHANGELOG.md)).

No code to deploy. The "tool" is three parts that Claude reads and writes each run:

| Part | What it is | Who changes it |
|---|---|---|
| **Rules** | [`SPEC.md`](SPEC.md): signals, hard stops, routing, copy rules, measurement | Admin |
| **Data** | A Google Sheet built from [`template/Signal_Log_Template.xlsx`](template/Signal_Log_Template.xlsx) | Tool + reps |
| **Tracking** | An Apollo contacts list (e.g. "Signal Tool - Touched") | Tool, after the send is confirmed in Gmail Sent |

## How it works

```
FIND  →  CHECK  →  LOG  →  APPROVE  →  SEND  →  CONFIRM  →  RESULTS (14 days)  →  LEARN (monthly)
Claude   10 hard   Sheet   rep sets    Apollo   Gmail Sent:  reply text from       Scoreboard:
         stops     row     Y in col O  task     date in Q,   Gmail                 Proven / Cut
                                                touched list
```

1. **Find:** each Active signal has an event-first detection method (one search across the whole account list, not account by account).
2. **Check:** every hit must pass 10 hard stops (evidence, exclusions, contact history, volume, approval, truth, routing, sources, compliance, measurement). Fail one and it's dropped.
3. **Log:** one row per hit. The sheet calculates freshness, company stage and pulls the signal definition and angle for every row, so you can see the library being applied.
4. **Approve:** nothing is sent until a rep marks the row Y.
5. **Send:** Claude creates an Apollo task (or enrolls in a sequence, if your rules allow it), and the rep sends it from their own inbox.
6. **Confirm:** Claude checks the rep's Gmail Sent folder. For each send it finds, it fills the send date (column Q) and then adds the contact to the touched list. A task the rep skips stays off the list, so cooldowns never block an account nobody contacted.
7. **Results:** two weeks after sending, Claude reads the actual reply text (Apollo's "replied" count includes bounces and auto-replies).
8. **Learn:** the Scoreboard marks each signal Hypothesis, Proven or Cut, and a kill rule tells you whether the whole program beats your baseline.

## Requirements

- Claude with these connectors: **Apollo**, **Gmail**, **Google Sheets**, **Google Drive**
- An Apollo account list of qualified accounts (your universe)
- A Google account for the Sheet (use your company account, not a personal one)

## Setup (about 30 minutes)

1. **Sheet:** upload `template/Signal_Log_Template.xlsx` to Google Drive and open it with Google Sheets (File → Save as Google Sheets).
2. **Fill the fact tabs:** Claims (approved wording for your product), Peer Proof (customers you can name, with revenue), Reps (who runs the tool). Delete the example rows.
3. **Edit the Signals tab:** set Active = Y for the 3 to 5 signals you'll start with, and rewrite each "Mapped angle" for your product.
4. **Set your baseline** on the Scoreboard: your current positive-reply rate per contact emailed.
5. **Apollo:** create a contacts list for touched contacts.
6. **Rules:** add `SPEC.md` to a Claude Project and fill in the bracketed placeholders.
7. **Optional:** set up Google Alerts (see SPEC.md, S03/S04) delivered to a Gmail label the tool reads.

## Running it

Open a chat in the Claude Project and paste the prompt in [`prompts/weekly-run.md`](prompts/weekly-run.md). After you send your tasks, paste the confirm-sends prompt from the same file. Two weeks after sending, run [`prompts/results-update.md`](prompts/results-update.md).

Run it by hand for 2 to 3 weeks before turning it into a saved skill or a scheduled task. The first runs always change the rules.

## Lessons from the first dry run

- Apollo job-change data has no date filter. Scan once per persona keyword instead of scanning every job change.
- Broad web searches for "launched an affiliate program" or "announced a partnership" mostly return huge brands. Google Alerts delivered to Gmail work better.
- Apollo's "hiring for" filter also matches partner-sales roles. Confirm every posting on a job board.
- A 30-day "any rep touched it" rule removes a lot of hits. That's the point: signals shouldn't stack on top of active outreach.
- When the target seat is open, route to the department head who owns that function, and keep the signal's angle.

## Repo contents

```
README.md                         this file
SPEC.md                           the rules Claude follows every run
CHANGELOG.md                      version history
prompts/weekly-run.md             paste to run the tool
prompts/results-update.md         paste to log reply results
template/Signal_Log_Template.xlsx the Google Sheet template
build/build_template.py           regenerates the template
```

## License

MIT
