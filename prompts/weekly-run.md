# Weekly run prompt

Paste this into a chat inside the Claude Project that holds `SPEC.md`. Replace the bracketed parts.

```
Run the signal tool weekly run for [your name]. Follow SPEC.md exactly. Read the Signals, Scoreboard, Claims, Peer Proof and Reps tabs of [your Sheet name or link] first. Log up to 10 verified hits to the Log tab with my name in column W, then show me the short list to approve. Ask before any paid Apollo search.
```

After the run:
1. In the Log, set **Approved (O)** to Y or N for your rows.
2. Tell Claude to create the Apollo tasks for the Y rows.
3. Send each task from your own inbox.
4. Paste the confirm-sends prompt below. Claude fills **Date sent (Q)** and adds each confirmed contact to the touched list. You don't fill Q yourself.

## Confirm-sends prompt

Run this after you've sent your tasks, or at the start of your next weekly run.

```
Confirm my signal tool sends. For my Log rows with an Apollo task created (P) and no Date sent (Q), check my Gmail Sent folder. For each send you find, fill Q with the send date, then add that contact to the touched list. Leave rows I haven't sent alone.
```
