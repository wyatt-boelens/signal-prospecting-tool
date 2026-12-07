"""Builds template/Signal_Log_Template.xlsx.

Run: python build/build_template.py   (needs openpyxl)
Upload the result to Google Drive and open it with Google Sheets.
Formulas are filled down for 500 Log rows so the file also works in Excel.
"""
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

N = 500  # Log rows with formulas
DARK = PatternFill("solid", fgColor="1F2937")
GREY = PatternFill("solid", fgColor="E5E7EB")
WHITE_BOLD = Font(bold=True, color="FFFFFF")
BLUE = Font(color="0000FF")

wb = Workbook()


def header(ws, cols):
    ws.append(cols)
    for c in ws[1]:
        c.font = WHITE_BOLD
        c.fill = DARK
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "A2"


def widths(ws, spec):
    for col, w in spec.items():
        ws.column_dimensions[col].width = w


def dropdown(ws, values, rng):
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(rng)


# ---------- Start Here ----------
sh = wb.active
sh.title = "Start Here"
rows = [
    ("Signal Log", ""),
    ("Every signal the tool finds, what happened after outreach, and which signals work. The rules live in SPEC.md in your Claude Project.", ""),
    ("", ""),
    ("Tab", "What it holds / who edits"),
    ("Log", "One row per signal hit. Claude fills A-N, P (task created), Q (date sent, after confirming the send in your Gmail Sent folder) and W. The rep fills O (approve) and R-U (results). H, M and X-Z calculate themselves."),
    ("Signals", "The signal library: definition, Active (Y/N), why it means 'now', who to contact, freshness, detection method, mapped angle. Admin only."),
    ("Scoreboard", "Hit rate and status per signal, kill rule, stage thresholds. Blue cells are inputs."),
    ("Claims", "Approved claim wording for your product. Only Confirmed rows are used in copy."),
    ("Peer Proof", "Customers you can cite, with revenue and stage. Only OK to cite = Y rows are named."),
    ("Reps", "Who uses the tool, their sending inbox and segment."),
    ("", ""),
    ("Weekly routine", ""),
    ("1. Run", "Paste the run prompt (prompts/weekly-run.md) into Claude."),
    ("2. Approve", "Set Approved (O) to Y or N for your rows. Nothing is sent without Y."),
    ("3. Send", "Claude creates Apollo tasks for Y rows. Send them from your own inbox."),
    ("4. Confirm", "Run the confirm-sends prompt. Claude checks your Gmail Sent folder, fills Date sent (Q) for each send it finds, then adds that contact to the touched list. A task you skip stays off the list."),
    ("5. Results", "After 14+ days, run the results prompt or fill R and S from the reply text."),
]
for r in rows:
    sh.append(r)
sh["A1"].font = Font(bold=True, size=16)
for r in (4, 12):
    for c in sh[r]:
        c.font = WHITE_BOLD
        c.fill = DARK
widths(sh, {"A": 22, "B": 110})
for row in sh.iter_rows():
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------- Log ----------
log = wb.create_sheet("Log")
cols = ["Date found", "Account", "Domain", "Signal ID", "What happened (fact only)", "Source URL",
        "Original publish date", "Days old", "Contact", "Title", "Persona", "Est. revenue ($)", "Stage",
        "Suggested opener", "Approved (Y/N)", "Apollo task created", "Date sent (confirmed in Gmail Sent)", "Reply type",
        "Meeting booked (Y/N)", "Won (Y/N)", "Live (Y/N)", "Notes", "Rep",
        "Signal (from library)", "Mapped angle (from library)", "Within freshness window?"]
header(log, cols)
log.freeze_panes = "C2"
log.append([date(2026, 11, 9), "EXAMPLE ROW (delete)", "example.com", "EXAMPLE",
            "Example Co. launched a partner program (program page live)", "https://example.com/partners",
            date(2026, 11, 2), None, "Jane Doe", "Head of Partnerships", "Partnerships", 12000000, None,
            "Subject: Example\n\nHey Jane, ...", "Y", date(2026, 11, 10), date(2026, 11, 10), "Positive",
            "N", "N", "N", "Format example only", "Rep Name"])
for c in log[2]:
    c.fill = GREY
    c.font = Font(italic=True, color="6B7280")
for r in range(2, N + 2):
    log[f"H{r}"] = f'=IF(AND(A{r}<>"",G{r}<>""),A{r}-G{r},"")'
    log[f"M{r}"] = (f'=IF(B{r}="","",IF(L{r}="","Unknown",IF(L{r}<Scoreboard!$B$29,"Small",'
                    f'IF(L{r}<Scoreboard!$B$30,"Mid-size","Large"))))')
    log[f"X{r}"] = (f'=IF(D{r}="","",IF(D{r}="EXAMPLE","Example only",'
                    f'IFERROR(VLOOKUP(D{r},Signals!$A$2:$J$40,2,FALSE),"NOT IN LIBRARY")))')
    log[f"Y{r}"] = (f'=IF(D{r}="","",IF(D{r}="EXAMPLE","Example only",'
                    f'IFERROR(VLOOKUP(D{r},Signals!$A$2:$J$40,9,FALSE),"NOT IN LIBRARY")))')
    log[f"Z{r}"] = (f'=IF(OR(D{r}="",H{r}=""),"",IF(D{r}="EXAMPLE","Example only",'
                    f'IF(H{r}<=IFERROR(VLOOKUP(D{r},Signals!$A$2:$J$40,7,FALSE),-1),"Yes","NO: STALE")))')
    for col in "AGPQ":
        log[f"{col}{r}"].number_format = "yyyy-mm-dd"
    log[f"L{r}"].number_format = "$#,##0"
widths(log, dict(A=11, B=24, C=18, D=9, E=40, F=30, G=12, H=8, I=18, J=22, K=13, L=14, M=10, N=50,
                 O=10, P=12, Q=11, R=16, S=10, T=9, U=8, V=40, W=16, X=32, Y=36, Z=14))
sig_ids = [f"S{i:02d}" for i in range(1, 14)] + ["EXAMPLE"]
dropdown(log, sig_ids, f"D2:D{N+1}")
dropdown(log, ["Affiliate", "Partnerships", "Growth", "Retention", "Exec"], f"K2:K{N+1}")
dropdown(log, ["Y", "N"], f"O2:O{N+1}")
dropdown(log, ["Positive", "Neutral", "Negative", "Not now", "Bounce or auto-reply", "None"], f"R2:R{N+1}")
dropdown(log, ["Y", "N"], f"S2:U{N+1}")
red = PatternFill("solid", fgColor="F8CCCC")
log.conditional_formatting.add(f"X2:Z{N+1}", FormulaRule(formula=['OR(LEFT(X2,2)="NO",X2="NOT IN LIBRARY")'], fill=red))

# ---------- Signals ----------
sg = wb.create_sheet("Signals")
header(sg, ["ID", "Signal", "Active (Y/N)", "Status (from Scoreboard)", "Why it means 'now'", "Allowed personas",
            "Fresh (days)", "Detection method", "Mapped angle (rewrite for your product)", "Copy rule"])
sg.freeze_panes = "C2"
signals = [
    ("S01", "New hire in a target function, especially from a bigger company", "N", "New mandate and early pressure to show results", "The hire's own persona", 120, "Apollo people search: title keywords + recent start date, employer in your universe", "A fast win in their channel that doesn't need more headcount", "Can mention the new role"),
    ("S02", "Known contact moves to a new target account", "Y", "Already knows you; new role, new budget", "That contact's persona", 90, "Apollo contacts search with job changed = true, one search per persona keyword; keep events in the last 90 days into fit accounts", "Reference the earlier contact + what you do for the new company", "Can mention the move"),
    ("S03", "Program launched, relaunched or moved platform (e.g. affiliate or partner program)", "Y", "Just set up; fastest path to adoption", "Owner of that program", 60, "Google Alerts into a Gmail label + per-account alerts for top accounts; verify on the company's site", "Plugs into what they just launched", "Can mention the launch"),
    ("S04", "Co-marketing, bundle or partnership announced", "Y", "Proven appetite for partner distribution", "Partnerships", 60, "Google Alerts into a Gmail label; verify on the company's site or press release", "Always-on version of what they just did once", "Can mention the partnership"),
    ("S05", "Price increase announced", "N", "Churn risk follows a price change", "Retention", 90, "News search", "A reason to stay that doesn't cost margin", "Timing only: never name it"),
    ("S06", "Role posted in the function you sell to, or an auto-reply names a successor", "Y", "Seat open or newly filled; the new owner wants early wins", "That function; if the seat is open, the department head who owns it", 45, "One Apollo company search (1 credit) on your universe + job titles + posted in the last 45 days; confirm each posting on a job board", "Fresh first touch on the core problem the role owns", "Never mention the job post"),
    ("S07", "New tier, plan or product launch", "N", "Needs distribution for the new offer", "Growth; Partnerships", 60, "News and blog search", "Distribution for the new offer", "Can mention the launch"),
    ("S08", "Loyalty or member-perks program launched", "N", "Already thinks in perks", "Retention; Partnerships", 90, "News and blog search", "Ready-made value for the new program", "Can mention the program"),
    ("S09", "Expansion into a new market or country", "N", "No audience there yet", "Growth; Partnerships", 90, "News search", "Reach in the new market", "Can mention the expansion"),
    ("S10", "Exec interview, podcast or post about a pain you solve", "N", "Stated pain, on the record", "Persona matching the topic", 90, "LinkedIn and podcast search", "Paraphrase their point, answer with your angle", "Paraphrase, never quote"),
    ("S11", "Public company filings mention the pain you solve", "N", "Pressure stated on the record", "Matching persona", 120, "Filings search", "Your value at their scale", "Paraphrase, never quote"),
    ("S12", "Heavy paid ads start, or ads abruptly stop", "N", "Paid pain, or a budget shift to performance channels", "Growth", 30, "Meta Ad Library check", "A channel that isn't an ad auction", "Timing only: never name ad spend"),
    ("S13", "App adds web checkout", "N", "New owned checkout needs traffic", "Growth; Partnerships", 90, "News and app search", "Distribution to the new checkout", "No legal commentary"),
]
for i, s in enumerate(signals):
    r = i + 2
    sg.append([s[0], s[1], s[2], f'=IFERROR(VLOOKUP($A{r},Scoreboard!$A$2:$H$14,8,FALSE),"")', s[3], s[4], s[5], s[6], s[7], s[8]])
dropdown(sg, ["Y", "N"], "C2:C40")
green = PatternFill("solid", fgColor="D9EFD9")
sg.conditional_formatting.add("A2:J40", FormulaRule(formula=['$C2="Y"'], fill=green))
widths(sg, dict(A=6, B=40, C=10, D=14, E=34, F=30, G=8, H=50, I=40, J=26))
for row in sg.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------- Scoreboard ----------
sb = wb.create_sheet("Scoreboard")
header(sb, ["Signal ID", "Logged", "Approved", "Sent", "Positive replies", "Meetings", "Positive rate", "Status"])
D = f"Log!$D$2:$D${N+1}"
for i in range(13):
    r = i + 2
    sb.append([f"S{i+1:02d}", f"=COUNTIF({D},$A{r})", f'=COUNTIFS({D},$A{r},Log!$O$2:$O${N+1},"Y")',
               f'=COUNTIFS({D},$A{r},Log!$Q$2:$Q${N+1},"<>")', f'=COUNTIFS({D},$A{r},Log!$R$2:$R${N+1},"Positive")',
               f'=COUNTIFS({D},$A{r},Log!$S$2:$S${N+1},"Y")', f'=IF(D{r}=0,"-",E{r}/D{r})',
               f'=IF(D{r}<30,"Hypothesis",IF(E{r}/D{r}>=$B$22/$B$21,"Proven",IF(E{r}=0,"Cut or rework","Hypothesis")))'])
    sb[f"G{r}"].number_format = "0.0%"
sb.append(["All signals", "=SUM(B2:B14)", "=SUM(C2:C14)", "=SUM(D2:D14)", "=SUM(E2:E14)", "=SUM(F2:F14)", '=IF(D15=0,"-",E15/D15)'])
sb["G15"].number_format = "0.0%"
blocks = {17: ("Kill rule (all signals combined)", None), 18: ("Baseline positive reply rate (replace)", 0.01),
          19: ("Baseline source", "Your positive replies / contacts emailed, last ~90 days"),
          21: ("Checkpoint 1: contacts sent", 60), 22: ("Positive replies needed at checkpoint 1", 3),
          23: ("Checkpoint 2: contacts sent", 120), 24: ("Contacts sent so far", "=D15"), 25: ("Positive replies so far", "=E15"),
          26: ("Status", '=IF(B24<B21,"Collecting data",IF(B24<B23,IF(B25>=B22,"Keep going",IF(B25>=1,"Extend to 120","Stop and rework")),IF(B25>=2*B22,"Keep going","Stop and rework")))'),
          28: ("Stage thresholds", None), 29: ("Small: revenue below ($)", 5000000), 30: ("Mid-size: revenue below ($)", 50000000)}
for r, (a, b) in blocks.items():
    sb[f"A{r}"] = a
    if b is not None:
        sb[f"B{r}"] = b
for r in (17, 28):
    sb[f"A{r}"].font = Font(bold=True)
for cell in ("B18", "B21", "B22", "B23", "B29", "B30"):
    sb[cell].font = BLUE
sb["B18"].number_format = "0.0%"
sb["B29"].number_format = sb["B30"].number_format = "$#,##0"
sb["A32"] = ("Status: Hypothesis until 30 sent; Proven at >= checkpoint ratio (3 of 60 = 5%); Cut or rework at 0 positive "
             "after 30. Positive = the reply text shows interest. Blue cells are inputs.")
widths(sb, dict(A=40, B=16, C=12, D=12, E=14, F=12, G=12, H=16))

# ---------- Claims ----------
cl = wb.create_sheet("Claims")
header(cl, ["#", "Claim (approved wording)", "Status", "Last verified", "Verified by", "Update when", "Notes"])
cl.append([1, "EXAMPLE: Customers see a 20% lift in X (replace with your own approved claim)", "Unconfirmed", "", "", "New data", "Delete this row"])
cl.append([2, "EXAMPLE: Calling the product something it isn't", "Never use", "", "", "", "Banned wording goes here too"])
dropdown(cl, ["Confirmed", "Unconfirmed", "Retired", "Never use"], "C2:C200")
widths(cl, dict(A=5, B=70, C=14, D=14, E=16, F=28, G=30))

# ---------- Peer Proof ----------
pp = wb.create_sheet("Peer Proof")
header(pp, ["Customer", "Domain", "Est. revenue ($)", "Stage", "Status", "OK to cite (Y/N)", "Last verified", "Notes"])
pp.append(["EXAMPLE Customer (delete)", "example.com", 12000000, None, "Live", "N", "", "Cite only with written OK"])
for r in range(2, 302):
    pp[f"D{r}"] = (f'=IF(A{r}="","",IF(C{r}="","Unknown",IF(C{r}<Scoreboard!$B$29,"Small",'
                   f'IF(C{r}<Scoreboard!$B$30,"Mid-size","Large"))))')
    pp[f"C{r}"].number_format = "$#,##0"
dropdown(pp, ["Signed", "Live", "Churned"], "E2:E301")
dropdown(pp, ["Y", "N"], "F2:F301")
widths(pp, dict(A=28, B=22, C=16, D=10, E=10, F=14, G=14, H=36))

# ---------- Reps ----------
rp = wb.create_sheet("Reps")
header(rp, ["Rep", "Email (sending inbox)", "Role", "Segment / accounts", "Start date", "Access checklist done (Y/N)", "Notes"])
rp.append(["Your Name", "you@yourcompany.com", "Admin", "All", "", "Y", "Owns SPEC.md and the fact tabs"])
dropdown(rp, ["Admin", "Rep"], "C2:C50")
widths(rp, dict(A=18, B=28, C=10, D=20, E=12, F=16, G=36))

wb.save("template/Signal_Log_Template.xlsx")
print("saved template/Signal_Log_Template.xlsx")
