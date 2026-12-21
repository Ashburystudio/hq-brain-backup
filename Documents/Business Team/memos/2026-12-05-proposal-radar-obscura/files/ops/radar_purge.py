"""Keep the radar short-lived: job rows older than N days (default 14) leave market/radar/radar.csv,
and contest rows leave market/radar/contests.csv the day after their deadline.
Run before every radar run and by the weekly task:  py ops/radar_purge.py [--days 14]
Self-check:  py ops/radar_purge.py --self-test
Rows with an unreadable date are kept and reported, so nothing is lost silently."""
import csv, datetime, os, pathlib, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
RADAR = ROOT / "market" / "radar" / "radar.csv"
CONTESTS = ROOT / "market" / "radar" / "contests.csv"
CONTEST_HEADER = ["found_date", "contest", "organizer", "link", "deadline", "cash_pool", "top_prize", "cash_awards",
                  "entry_fee", "tool_lock", "format", "rights", "cash", "odds", "fit", "rights_score", "effort",
                  "total", "grade", "flags", "status"]
HEADER = ["found_date", "company", "title", "bucket", "link", "deadline", "pay", "fit", "pay_score",
          "credibility", "rights", "effort", "total", "grade", "flags", "status"]


def purge(path, days, today=None, header=HEADER, by_deadline=False):
    """Jobs: drop rows whose found_date is more than `days` old. Contests (by_deadline): drop rows whose deadline has passed."""
    today = today or datetime.date.today()
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(header)
        return 0, 0, 0
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or header
        rows = list(reader)
    keep, dropped, unreadable = [], 0, 0
    for r in rows:
        col = "deadline" if by_deadline else "found_date"
        try:
            d = datetime.date.fromisoformat((r.get(col) or "").strip())
        except ValueError:
            unreadable += 1
            keep.append(r)
            continue
        if (d < today) if by_deadline else ((today - d).days > days):
            dropped += 1
        else:
            keep.append(r)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(keep)
    os.replace(tmp, path)
    return len(keep), dropped, unreadable


def self_test():
    today = datetime.date(2026, 12, 20)
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "radar.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(HEADER)
            w.writerow(["2026-12-01"] + ["old"] * 15)   # 19 days: dropped
            w.writerow(["2026-12-06"] + ["edge"] * 15)  # 14 days: kept
            w.writerow(["2026-12-19"] + ["new"] * 15)   # 1 day: kept
            w.writerow(["someday"] + ["bad"] * 15)      # unreadable: kept
        kept, dropped, bad = purge(p, 14, today)
        assert (kept, dropped, bad) == (3, 1, 1), (kept, dropped, bad)
        with open(p, newline="", encoding="utf-8") as f:
            assert "old" not in f.read()
        c = pathlib.Path(d) / "contests.csv"
        with open(c, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CONTEST_HEADER)
            w.writerow(["2026-11-01", "closed", "x", "l", "2026-12-19"] + ["c"] * 16)  # deadline passed: dropped
            w.writerow(["2026-11-01", "today", "x", "l", "2026-12-20"] + ["t"] * 16)   # deadline today: kept
            w.writerow(["2026-10-01", "open", "x", "l", "2027-01-07"] + ["o"] * 16)    # found long ago, still open: kept
            w.writerow(["2026-12-01", "tbd", "x", "l", "rolling"] + ["r"] * 16)        # unreadable deadline: kept
        assert purge(c, 14, today, CONTEST_HEADER, by_deadline=True) == (3, 1, 1)
        with open(c, newline="", encoding="utf-8") as f:
            assert "closed" not in f.read()
        missing = pathlib.Path(d) / "sub" / "radar.csv"
        assert purge(missing, 14, today) == (0, 0, 0) and missing.exists()
    print("radar_purge self-test: OK")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
        sys.exit(0)
    days = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 14
    kept, dropped, bad = purge(RADAR, days)
    print(f"radar_purge jobs: kept {kept}, removed {dropped} older than {days} days"
          + (f", {bad} rows with an unreadable date kept" if bad else ""))
    kept, dropped, bad = purge(CONTESTS, days, header=CONTEST_HEADER, by_deadline=True)
    print(f"radar_purge contests: kept {kept}, removed {dropped} past their deadline"
          + (f", {bad} rows with an unreadable deadline kept" if bad else ""))
