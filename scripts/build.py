"""Build the US labor force participation rate (all, men, women; ages 16+ and 25-54), monthly since January 1948,
from the Bureau of Labor Statistics' bulk file for the Current Population Survey.

The bulk file is about 400 MB, but it is sorted by series and these six sit in its first 5 MB, so the script reads
it line by line and hangs up once it has them: two short requests per run, no API key and no daily limit.
BLS serves the full history every time, so its January revisions arrive without any merging.
Writes data/participation-rate.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "participation-rate.csv"
BASE = "https://download.bls.gov/pub/time.series/ln/"
UA = "DataHub (+https://datahub.io)"
MAX_BYTES = 40_000_000  # give up rather than read the whole file if BLS ever reorders it

RATE = "(Seas) Labor Force Participation Rate"
SERIES = {  # id: (title BLS gives it, age group, sex), in output order
    "LNS11300000": (RATE, "16 and over", "All"),
    "LNS11300001": (f"{RATE} - Men", "16 and over", "Men"),
    "LNS11300002": (f"{RATE} - Women", "16 and over", "Women"),
    "LNS11300060": (f"{RATE} - 25-54 yrs.", "25 to 54", "All"),
    "LNS11300061": (f"{RATE} - 25-54 yrs., Men", "25 to 54", "Men"),
    "LNS11300062": (f"{RATE} - 25-54 yrs., Women", "25 to 54", "Women"),
}
HEADER = ["month", "age_group", "sex", "participation_rate", "series_id"]


def rows_for_series(name, columns):
    """Yield the rows of a BLS tab-separated file that belong to SERIES, stopping once past the last of them."""
    req = urllib.request.Request(BASE + name, headers={"User-Agent": UA})
    last, read = max(SERIES), 0
    with urllib.request.urlopen(req, timeout=120) as resp:
        head = [h.strip() for h in resp.readline().decode().split("\t")]
        assert head[:len(columns)] == columns, f"{name}: header changed: {head}"
        for line in resp:
            read += len(line)
            cells = [c.strip() for c in line.decode().rstrip("\r\n").split("\t")]
            if cells[0] in SERIES:
                yield dict(zip(head, cells))
            elif cells[0] > last:
                return
            assert read < MAX_BYTES, f"{name}: series not found in the first {MAX_BYTES} bytes"


def fetch():
    titles = {r["series_id"]: r["series_title"] for r in rows_for_series("ln.series", ["series_id", "lfst_code", "periodicity_code", "series_title"])}
    assert titles == {k: v[0] for k, v in SERIES.items()}, f"series titles changed: {titles}"
    data = {s: {} for s in SERIES}
    for r in rows_for_series("ln.data.1.AllData", ["series_id", "year", "period", "value", "footnote_codes"]):
        assert r["period"][0] == "M" and 1 <= int(r["period"][1:]) <= 12, r
        month = f"{r['year']}-{r['period'][1:]}-01"
        assert month not in data[r["series_id"]], f"repeated: {r}"
        if r["value"] == "-":  # not collected; stays blank, never filled
            assert r["footnote_codes"], f"missing value without a BLS footnote: {r}"
            data[r["series_id"]][month] = ""
        else:
            assert 25 < float(r["value"]) < 100, r
            data[r["series_id"]][month] = r["value"]
    return data


def check(data):
    months = list(data["LNS11300000"])
    y, m = 1948, 1
    for month in months:
        assert month == f"{y}-{m:02d}-01", f"expected {y}-{m:02d}, got {month}"
        y, m = (y, m + 1) if m < 12 else (y + 1, 1)
    assert len(months) >= 947, len(months)
    for s, values in data.items():
        assert list(values) == months, f"{s}: months differ from the total"
    for all_, men, women in (("LNS11300000", "LNS11300001", "LNS11300002"), ("LNS11300060", "LNS11300061", "LNS11300062")):
        for month in months:
            trio = [data[s][month] for s in (women, all_, men)]
            assert all(trio) or not any(trio), f"{month}: only some series are missing"
            if all(trio):
                assert float(trio[0]) <= float(trio[1]) <= float(trio[2]), f"{month}: total outside men and women: {trio}"
    blanks = [month for month in months if not data["LNS11300000"][month]]
    assert "2025-10-01" in blanks and len(blanks) <= 6, f"unexpected gaps: {blanks}"
    return months


def check_against_published(data, months):
    """BLS revises the last five years or so each January. A change to anything older needs a person to look."""
    if not OUT.exists():
        return
    oldest_revisable = f"{int(months[-1][:4]) - 7}-01-01"
    revised = 0
    with open(OUT, newline="") as f:
        for r in csv.DictReader(f):
            new = data[r["series_id"]].get(r["month"])
            assert new is not None, f"month disappeared: {r}"
            if new != r["participation_rate"]:
                assert r["month"] >= oldest_revisable, f"old value changed to {new}: {r}"
                revised += 1
    print(f"{revised} published values revised by BLS")


def stale_headlines(data):
    """The page quotes these peaks by month. Say so if new data or a revision moves them."""
    out = []
    for s, who, peak, month in (("LNS11300002", "women 16+", 60.3, "2000-04-01"), ("LNS11300062", "women 25-54", 78.5, "2026-03-01")):
        values = {m: float(v) for m, v in data[s].items() if v}
        top = max(values.values())
        at = [m for m in values if values[m] == top]
        if (top, at) != (peak, [month]):
            out.append(f"peak for {who} is now {top} in {', '.join(at)}; the page says {peak} in {month}")
    return out


def main():
    data = fetch()
    months = check(data)
    check_against_published(data, months)
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEADER)
        for s, (_, age, sex) in SERIES.items():
            w.writerows([month, age, sex, value, s] for month, value in data[s].items())
    print(f"{len(months)} months x {len(SERIES)} series, {months[0][:7]} to {months[-1][:7]}")
    stale = "; ".join(stale_headlines(data))
    if stale:
        print(f"::warning::{stale}")
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as f:
                f.write(f"stale={stale}\n")


if __name__ == "__main__":
    main()
