"""Tests for fetch_instagram.py using a pretend Instagram (no network, no real token).
Run: python .claude/skills/content-learning/scripts/test_fetch_instagram.py
These prove the script's own logic. They do NOT prove the real Instagram API behaves as the pretend one does."""
import contextlib
import datetime as dt
import io
import json
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fetch_instagram as F  # noqa: E402

POSTS = "id,film,series,episode,account,platform,format,date_posted,url,length_s,structure,hook,look,explore,model,credits,robert_min,qa,notes\n"
METS = "post_id,date_checked,views,reach,likes,comments,saves,shares,profile_visits,follows,link_clicks,inquiries,avg_watch_s,followers\n"
TOKEN = "IGAAsecretTOKEN123"


class Fake:
    """Pretend Instagram. Records every URL it is asked for."""

    def __init__(self):
        self.urls, self.media, self.fail = [], [], {}
        self.followers, self.refresh_count = 1200, 0
        self.insights = {"views": 900, "reach": 700, "saved": 40, "shares": 12, "likes": 80, "comments": 5,
                         "ig_reels_avg_watch_time": 6500, "profile_visits": 9, "follows": 2}

    def __call__(self, url):
        self.urls.append(url)
        u = urllib.parse.urlparse(url)
        q = dict(urllib.parse.parse_qsl(u.query))
        path = u.path.split("/", 2)[2] if u.path.startswith("/v") else u.path.lstrip("/")
        if q.get("access_token") in self.fail.get("badtokens", ()):
            return 400, {"error": {"message": "Error validating access token: Session has expired", "code": 190}}
        if path == "refresh_access_token":
            self.refresh_count += 1
            return 200, {"access_token": "IGAAnewTOKEN456", "token_type": "bearer", "expires_in": 5183944}
        if path == "me":
            return 200, {"user_id": "1784", "username": "ashbury_studio", "followers_count": self.followers}
        if path == "me/media":
            return 200, {"data": self.media, "paging": {}}
        if path.endswith("/insights"):
            if "permission" in self.fail:
                return 400, {"error": {"message": "(#10) Application does not have permission", "code": 10}}
            asked = q["metric"].split(",")
            bad = [m for m in asked if m in self.fail.get("metrics", ())]
            if bad:
                return 400, {"error": {"message": f"metric {bad[0]} not supported", "code": 100}}
            return 200, {"data": [{"name": m, "period": "lifetime", "values": [{"value": self.insights[m]}]} for m in asked]}
        return 404, {"error": {"message": "unknown", "code": 803}}


def media(i, date, prod="REELS", code=None):
    return {"id": f"1790{i}", "caption": f"caption {i}\nline two", "media_type": "VIDEO", "media_product_type": prod,
            "permalink": f"https://www.instagram.com/reel/{code or 'CODE' + str(i)}/", "timestamp": f"{date}T14:03:00+0000"}


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "team"
        (self.root / "results").mkdir(parents=True)
        (self.root / "results" / "posts.csv").write_text(POSTS)
        (self.root / "results" / "metrics.csv").write_text(METS)
        self.cfg = Path(self.tmp.name) / "ig" / "instagram.json"
        self.fake = Fake()
        self.today = dt.date(2026, 12, 10)

    def tearDown(self):
        self.tmp.cleanup()

    def config(self, accounts=None, **extra):
        accounts = accounts or {"ashbury": {"token": TOKEN, "user_id": "1784", "username": "ashbury_studio",
                                            "token_date": "2026-12-01", "expires_at": "2027-01-30", "track_from": "2026-11-01"}}
        F.save_config(self.cfg, {"accounts": accounts, "api_version": "v26.0", "avg_watch_unit": "ms", **extra})

    def posts(self, *rows):
        (self.root / "results" / "posts.csv").write_text(POSTS + "".join(rows))

    def go(self, today=None, **kw):
        with contextlib.redirect_stdout(io.StringIO()):
            return F.run(self.root, today or self.today, getter=self.fake, cfg_file=str(self.cfg), **kw)

    def mets(self):
        return F.read_csv(self.root / "results" / "metrics.csv", F.METRIC_COLS)


class Tests(Case):
    def test_no_config(self):
        code, lines = self.go()
        self.assertEqual(code, 2)
        self.assertIn("NO CONFIG", lines[0])
        self.assertEqual(self.mets(), [])

    def test_link_by_url_and_snapshot(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/?igsh=zz,28,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        code, _ = self.go()
        self.assertEqual(code, 0)
        m = self.mets()
        self.assertEqual(len(m), 1)
        self.assertEqual((m[0]["post_id"], m[0]["saves"], m[0]["views"], m[0]["avg_watch_s"], m[0]["followers"]),
                         ("P-001", "40", "900", "6.5", "1200"))
        self.assertEqual(m[0]["profile_visits"], "")        # reels don't ask for it
        self.go()                                            # same day again: no duplicate row
        self.assertEqual(len(self.mets()), 1)

    def test_snapshot_slots_over_days(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/,28,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        got = []
        for d in range(4, 40):
            self.go(today=dt.date(2026, 12, 1) + dt.timedelta(days=d))
            got = [(dt.date.fromisoformat(r["date_checked"]) - dt.date(2026, 12, 3)).days for r in self.mets()]
        self.assertEqual(got, [2, 7, 14, 30])

    def test_manual_numbers_count_as_snapshots(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/,28,,,,no,,,,,\n")
        (self.root / "results" / "metrics.csv").write_text(METS + "P-001,2026-12-10,500,,,,30,,,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        self.go()                                            # age 7, a snapshot at age 7 already exists
        self.assertEqual(len(self.mets()), 1)

    def test_same_day_link_only_when_unambiguous(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,Instagram,reel,2026-12-08,,28,,,,no,,,,,\n",
                   "P-002,f2,,,ashbury,Instagram,reel,2026-12-02,,28,,,,no,,,,,\n",
                   "P-003,f3,,,ashbury,Instagram,reel,2026-12-02,,28,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-08"), media(2, "2026-12-02")]
        _, lines = self.go()
        rows = {r["media_id"]: r["post_id"] for r in F.read_csv(self.root / "results" / "ig-media.csv", F.MEDIA_COLS)}
        self.assertEqual(rows["17901"], "P-001")              # one post, one media that day
        self.assertEqual(rows["17902"], "")                   # two posts on 12-02: not guessed
        self.assertTrue(any(l.startswith("UNLINKED ashbury media 17902") for l in lines))

    def test_track_from_ignores_old_posts(self):
        self.config()
        self.fake.media = [media(1, "2026-10-20"), media(2, "2026-12-05")]
        _, lines = self.go()
        ids = [r["media_id"] for r in F.read_csv(self.root / "results" / "ig-media.csv", F.MEDIA_COLS)]
        self.assertEqual(ids, ["17902"])

    def test_stories_and_ads_skipped(self):
        self.config()
        self.fake.media = [media(1, "2026-12-05", prod="STORY"), media(2, "2026-12-05", prod="AD"), media(3, "2026-12-05", prod="FEED")]
        self.go()
        ids = [r["media_id"] for r in F.read_csv(self.root / "results" / "ig-media.csv", F.MEDIA_COLS)]
        self.assertEqual(ids, ["17903"])

    def test_unsupported_metric_falls_back_one_by_one(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/,28,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        self.fake.fail["metrics"] = ("ig_reels_avg_watch_time",)
        code, lines = self.go()
        self.assertEqual(code, 0)
        m = self.mets()[0]
        self.assertEqual((m["saves"], m["avg_watch_s"]), ("40", ""))   # blank = unknown, never invented
        self.assertTrue(any("some numbers unavailable" in l for l in lines))

    def test_permission_error_reported(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/,28,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        self.fake.fail["permission"] = True
        code, lines = self.go()
        self.assertEqual(code, 1)
        self.assertTrue(any(l.startswith("NO_INSIGHTS ashbury") for l in lines))
        self.assertEqual(self.mets(), [])

    def test_token_refresh_when_30_days_left(self):
        self.config({"ashbury": {"token": TOKEN, "username": "x", "token_date": "2026-11-05", "expires_at": "2026-12-30", "track_from": "2026-11-01"}})
        self.go()
        self.assertEqual(self.fake.refresh_count, 1)
        a = F.load_config(self.cfg)["accounts"]["ashbury"]
        self.assertEqual((a["token"], a["token_date"]), ("IGAAnewTOKEN456", "2026-12-10"))
        self.assertEqual(a["expires_at"], "2027-02-07")      # 5183944 seconds from 2026-12-10
        self.go()                                             # now 60 days left: no second refresh
        self.assertEqual(self.fake.refresh_count, 1)

    def test_no_refresh_when_plenty_left(self):
        self.config()
        self.go()
        self.assertEqual(self.fake.refresh_count, 0)

    def test_dead_token_does_not_stop_other_account(self):
        self.config({"ashbury": {"token": "DEAD", "username": "a", "token_date": "2026-12-01", "expires_at": "2027-01-30", "track_from": "2026-11-01"},
                    "personal": {"token": TOKEN, "username": "p", "token_date": "2026-12-01", "expires_at": "2027-01-30", "track_from": "2026-11-01"}})
        self.fake.fail["badtokens"] = ("DEAD",)
        code, lines = self.go()
        self.assertEqual(code, 1)
        self.assertTrue(any(l.startswith("TOKEN ashbury") for l in lines))
        self.assertTrue(any(l.startswith("OK personal") for l in lines))
        log = F.read_csv(self.root / "results" / "fetch-log.csv", F.LOG_COLS)
        self.assertEqual({r["account"]: r["status"] for r in log}, {"ashbury": "TOKEN", "personal": "OK"})

    def test_read_only_and_token_never_leaks(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/,28,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        self.fake.fail["permission"] = True
        self.go()
        for u in self.fake.urls:
            p = urllib.parse.urlparse(u)
            self.assertEqual((p.scheme, p.netloc), ("https", "graph.instagram.com"))
            self.assertTrue(F.ALLOWED.match(p.path), p.path)
        for f in (self.root / "results").iterdir():
            if f.is_file():
                self.assertNotIn(TOKEN, f.read_text(encoding="utf-8"), f.name)
        with self.assertRaises(ValueError):
            F.Api(TOKEN, getter=self.fake).get("/me/messages")

    def test_http_layer_only_sends_get(self):
        seen = []

        class Resp:
            status = 200
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def read(self): return b'{"data": []}'

        def fake_urlopen(req, timeout=0):
            seen.append(req.get_method())
            return Resp()

        real = F.urllib.request.urlopen
        F.urllib.request.urlopen = fake_urlopen
        try:
            F.http_get("https://graph.instagram.com/v26.0/me?access_token=x")
        finally:
            F.urllib.request.urlopen = real
        self.assertEqual(seen, ["GET"])

    def test_avg_watch_unit_warning(self):
        self.config()
        self.posts("P-001,f1,,,ashbury,instagram,reel,2026-12-03,https://www.instagram.com/reel/CODE1/,3,,,,no,,,,,\n")
        self.fake.media = [media(1, "2026-12-03")]
        _, lines = self.go()
        self.assertTrue(any("longer than the post" in l for l in lines))

    def test_setup_saves_and_checks_account(self):
        self.fake.media = [media(1, "2026-12-03")]
        answers = iter(["yes"])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = F.setup(self.root, "ashbury", self.today, getter=self.fake, ask=lambda _: next(answers),
                           ask_secret=lambda _: TOKEN + "\n", cfg_file=str(self.cfg))
        self.assertEqual(code, 0)
        self.assertNotIn(TOKEN, out.getvalue())
        a = F.load_config(self.cfg)["accounts"]["ashbury"]
        self.assertEqual((a["token"], a["username"], a["track_from"], a["expires_at"]), (TOKEN, "ashbury_studio", "2026-12-10", "2027-02-08"))
        self.assertIn("Insights test: OK", out.getvalue())

    def test_setup_wrong_account_saves_nothing(self):
        with contextlib.redirect_stdout(io.StringIO()):
            code = F.setup(self.root, "personal", self.today, getter=self.fake, ask=lambda _: "no",
                           ask_secret=lambda _: TOKEN, cfg_file=str(self.cfg))
        self.assertEqual(code, 1)
        self.assertFalse(self.cfg.exists())

    def test_setup_insights_blocked_saves_nothing(self):
        self.fake.media = [media(1, "2026-12-03")]
        self.fake.fail["permission"] = True
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = F.setup(self.root, "ashbury", self.today, getter=self.fake, ask=lambda _: "yes",
                           ask_secret=lambda _: TOKEN, cfg_file=str(self.cfg))
        self.assertEqual(code, 1)
        self.assertIn("instagram_business_manage_insights", out.getvalue())
        self.assertFalse(self.cfg.exists())

    def test_status(self):
        self.config()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(F.status(self.root, self.today, str(self.cfg)), 0)
        self.assertIn("token ends in 51 days", out.getvalue())
        self.assertNotIn(TOKEN, out.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
