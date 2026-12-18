"""Build data/*.csv from the three CDC/NCHS workbooks in archive/.
    python3 scripts/build.py        (needs openpyxl)

  data/us-marriage-divorce-national.csv  one row per year, 2000-2024: counts, population, rates
  data/us-marriage-divorce-states.csv    one row per state and year (1990, 1995, 2000-2024): rates
Footnote markers in the national year cells (e.g. '20141') are removed and their footnote text
goes into a note column; '---' (data not available) becomes an empty cell. State rates are rounded
to one decimal, as published (three New Mexico values carry spreadsheet noise); the 2023 state marriage
rates, which repeat 2022 in the source, are left empty. Rates are per 1,000
total population. Values are copied unchanged. The build stops if a title, header or footnote
changes, a year is missing, or the state list is not the 50 states plus DC.
"""
import csv, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"


def fail(msg):
    raise SystemExit(f"build: {msg}")


def rows(name):
    ws = openpyxl.load_workbook(A / name, data_only=True).worksheets[0]
    return [list(r) for r in ws.iter_rows(values_only=True) if any(c is not None for c in r)]


# National: two stacked tables (marriages, then divorces), each with numbered footnotes below it.
nat = rows("national-marriage-divorce-rates-00-24.xlsx")
starts = [i for i, r in enumerate(nat) if r[0] in ("Year",)]
if len(starts) != 2 or nat[starts[0]][1] != "Marriages" or nat[starts[1]][1] != "Divorces & annulments":
    fail("national tables changed")
national = {}
for t, (kind, s) in enumerate(zip(("marriage", "divorce"), starts)):
    end = starts[1] - 1 if t == 0 else len(nat)
    body = [r for r in nat[s + 1:end] if re.fullmatch(r"\d{4}\d?", str(r[0]).strip())]
    notes = {m[1]: m[2].strip() for r in nat[s + 1:end] if (m := re.fullmatch(r"(\d) ?(Excludes .*)", str(r[0]).strip()))}
    for r in body:
        y = str(r[0]).strip()
        year, mark = y[:4], y[4:]
        if mark and mark not in notes:
            fail(f"{kind} {y}: no footnote {mark}")
        row = national.setdefault(year, {"year": int(year)})
        prefix = "marriages" if kind == "marriage" else "divorces"
        row[prefix] = r[1]
        row[f"{kind}_population"] = r[2]
        row[f"{kind}_rate"] = r[3]
        row[f"{kind}_note"] = notes.get(mark, "")
years = sorted(national)
if years[0] != "2000" or years != [str(y) for y in range(2000, int(years[-1]) + 1)]:
    fail(f"national years: {years}")

# States: one wide table per measure, years across.
states = {}
for kind, name in (("marriage_rate", "state-marriage-rates-90-95-00-24.xlsx"), ("divorce_rate", "state-divorce-rates-90-95-00-24.xlsx")):
    t = rows(name)
    hdr = [i for i, r in enumerate(t) if r[0] is None and isinstance(r[1], int)]
    if len(hdr) != 1:
        fail(f"{name}: year header not found")
    ys = [int(y) for y in t[hdr[0]][1:] if y is not None]
    for r in t[hdr[0] + 1:]:
        st = str(r[0]).strip()
        if st.startswith("---") or st.startswith("Note") or st.startswith("Source") or re.match(r"\d ", st):
            continue
        st = re.sub(r"\s+\d$", "", st)  # 'California 1' -> 'California'
        for y, v in zip(ys, r[1:]):
            if v in (None, "---"):
                v = ""
            elif not isinstance(v, (int, float)):
                fail(f"{name} {st} {y}: bad value {v!r}")
            else:
                v = round(v, 1)  # New Mexico 2013-2015 divorce rates carry spreadsheet noise (3.4374165...)
            states.setdefault((st, y), {"state": st, "year": y})[kind] = v
# In the 2000-2024 edition every state's 2023 marriage rate equals its 2022 rate (51 of 51), while
# the national rate changed; this is an error in the source, so those 51 cells are left empty.
if all(states[(s, 2023)]["marriage_rate"] == states[(s, 2022)]["marriage_rate"] for s, y in states if y == 2023):
    for s, y in list(states):
        if y == 2023:
            states[(s, y)]["marriage_rate"] = ""
names = {s for s, _ in states}
if len(names) != 51 or "District of Columbia" not in names:
    fail(f"{len(names)} states")

nat_fields = ["year", "marriages", "marriage_population", "marriage_rate", "marriage_note", "divorces", "divorce_population", "divorce_rate", "divorce_note"]
with open(ROOT / "data" / "us-marriage-divorce-national.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=nat_fields, lineterminator="\n")
    w.writeheader()
    w.writerows(national[y] for y in years)
with open(ROOT / "data" / "us-marriage-divorce-states.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["state", "year", "marriage_rate", "divorce_rate"], lineterminator="\n")
    w.writeheader()
    w.writerows(sorted(states.values(), key=lambda r: (r["state"], r["year"])))
print(f"national: {len(years)} years; states: {len(states)} rows")
