"""Tests for judge.py: python -m unittest discover -s tools -p "test_*.py" """

from __future__ import annotations

import unittest

import judge

BAR, SEAM_FLAG = 95.0, 40


def frame(n, coverage=100.0, strays=(), seam=0, seam_boxes=(), pens="AAAA0000", rgba="BBBB0000", ramps=None):
    return {"frame": n, "coverage": coverage, "strays": list(strays), "seam": seam,
            "seam_boxes": list(seam_boxes), "uncoloured_box": None, "pens": pens, "rgba": rgba,
            "ramps": ramps or {"sky": 5000, "ground": 3000}}


class Grouping(unittest.TestCase):
    def test_same_spot_across_frames_is_one_issue(self):
        frs = [frame(100, strays=[(184, 18, 184, 18)]), frame(200, strays=[(185, 19, 185, 19)]),
               frame(300, strays=[(50, 50, 50, 50)])]
        issues = judge.group_issues(frs, BAR, SEAM_FLAG)
        self.assertEqual([(i["at"], i["frames"]) for i in issues], [("184,18", [100, 200]), ("50,50", [300])])

    def test_coverage_is_one_issue_with_the_worst_value(self):
        frs = [frame(1, coverage=82.2), frame(2, coverage=71.9), frame(3)]
        (issue,) = judge.group_issues(frs, BAR, SEAM_FLAG)
        self.assertEqual((issue["kind"], issue["worst"], issue["frames"]), ("coverage", 71.9, [1, 2]))

    def test_seams_only_in_flagged_frames(self):
        frs = [frame(1, seam=12, seam_boxes=[((0, 0, 11, 0), 12)]),
               frame(2, seam=60, seam_boxes=[((0, 0, 59, 0), 60)])]
        (issue,) = judge.group_issues(frs, BAR, SEAM_FLAG)
        self.assertEqual((issue["kind"], issue["frames"], issue["worst"]), ("seam", [2], 60))


    def test_dashed_seam_is_one_issue_across_frames(self):
        dashes = [((x, 150, x + 6, 150), 7) for x in range(15, 130, 8)]
        frs = [frame(1, seam=sum(p for _, p in dashes), seam_boxes=dashes),
               frame(2, seam=sum(p for _, p in dashes[3:]), seam_boxes=dashes[3:])]
        (issue,) = judge.group_issues(frs, BAR, SEAM_FLAG)
        self.assertEqual((issue["frames"], issue["box"][0], issue["box"][2]), ([1, 2], 15, 133))


class Labelling(unittest.TestCase):
    def issues(self):
        return judge.group_issues([frame(1, strays=[(184, 18, 184, 18)], coverage=90.0)], BAR, SEAM_FLAG)

    def test_new_without_baseline_or_accept(self):
        self.assertEqual({i["status"] for i in judge.label_issues(self.issues(), "s", [], None)}, {"new"})

    def test_accept_by_place_kind_and_pattern(self):
        accept = [{"scenario": "s*", "kind": "stray", "at": ["186,20"], "reason": "caps"},
                  {"scenario": "s", "kind": "coverage", "min_coverage": 85, "reason": "intro"}]
        out = judge.label_issues(self.issues(), "scen", accept, None)
        self.assertEqual({(i["kind"], i["status"]) for i in out}, {("stray", "accepted"), ("coverage", "new")})
        out = judge.label_issues(self.issues(), "s", accept, None)
        self.assertEqual({i["status"] for i in out}, {"accepted"})

    def test_accept_elsewhere_does_not_match(self):
        accept = [{"scenario": "s", "kind": "stray", "at": ["100,100"], "reason": "x"}]
        out = judge.label_issues(self.issues(), "s", accept, None)
        self.assertEqual(out[0]["status"], "new")

    def test_known_from_baseline_and_coverage_must_not_drop(self):
        base = {"issues": [{"kind": "stray", "at": "184,18"}, {"kind": "coverage", "at": "0,0", "worst": 92.0}]}
        out = judge.label_issues(self.issues(), "s", [], base)
        self.assertEqual({(i["kind"], i["status"]) for i in out}, {("stray", "known"), ("coverage", "new")})

    def test_moved_strays_within_the_baseline_count(self):
        frs = [frame(1, strays=[(10, 10, 10, 10), (90, 90, 90, 90)])]
        base = {"issues": [{"kind": "stray", "at": "40,40"}]}
        out = judge.label_issues(judge.group_issues(frs, BAR, SEAM_FLAG), "s", [], base)
        self.assertEqual(sorted(i["status"] for i in out), ["moved", "new"])


class Verdicts(unittest.TestCase):
    base = {"pens": "AAAA0000", "rgba": "BBBB0000", "coverage": 100.0, "strays": 0, "seam": 0,
            "ramps": {"sky": 5000, "ground": 3000}}

    def verdict(self, fr, check=None, base=base, new=()):
        return judge.check_verdict(fr, check or {"hash": "AAAA0000"}, base, set(new))

    def test_same(self):
        self.assertEqual(self.verdict(frame(1))["verdict"], "same")

    def test_drift_when_pens_change_and_colour_is_no_worse(self):
        self.assertEqual(self.verdict(frame(1, pens="CCCC0000", rgba="DDDD0000"))["verdict"], "drift")

    def test_pack_when_only_colour_changes(self):
        v = self.verdict(frame(1, rgba="DDDD0000", ramps={"sky": 8000}))
        self.assertEqual((v["verdict"], v["ramps_lost"]), ("pack", ["ground"]))

    def test_look_on_coverage_drop_seam_growth_or_new_issue(self):
        self.assertEqual(self.verdict(frame(1, coverage=98.0))["verdict"], "look")
        self.assertEqual(self.verdict(frame(1, seam=60))["verdict"], "look")
        self.assertEqual(self.verdict(frame(1), new=[1])["verdict"], "look")

    def test_new_without_baseline(self):
        self.assertEqual(self.verdict(frame(1), base=None)["verdict"], "new")
        self.assertEqual(self.verdict(frame(1, pens="CCCC0000"), base=None)["verdict"], "drift")

    def test_scenario_takes_the_most_serious(self):
        checks = [{"verdict": "same"}, {"verdict": "drift"}]
        self.assertEqual(judge.scenario_verdict(checks, [], True), "drift")
        self.assertEqual(judge.scenario_verdict(checks, [{"status": "new"}], True), "look")
        self.assertEqual(judge.scenario_verdict([{"verdict": "same"}], [], False), "new")


class Baselines(unittest.TestCase):
    def test_bless_then_rerun_is_same(self):
        fr = frame(800, strays=[(184, 18, 184, 18)])
        issues = judge.label_issues(judge.group_issues([fr], BAR, SEAM_FLAG), "s", [], None)
        check = judge.check_verdict(fr, {"hash": "AAAA0000"}, None, set())
        base = judge.make_baseline([check], issues)
        again = judge.label_issues(judge.group_issues([fr], BAR, SEAM_FLAG), "s", [], base)
        self.assertEqual([i["status"] for i in again], ["known"])
        v = judge.check_verdict(fr, {"hash": "AAAA0000"}, base["checks"]["800"], set())
        self.assertEqual(v["verdict"], "same")
        self.assertEqual(judge.scenario_verdict([v], again, True), "same")


class Files(unittest.TestCase):
    def test_accept_list_parses(self):
        self.assertIsInstance(judge.read_accept(), list)

    def test_toml_arrays_of_tables(self):
        t = judge.read_toml('a = 1\n[[accept]]\nat = ["1,2",\n "3,4"]  # x\nreason = "a # b"\n')
        self.assertEqual(t, {"a": 1, "accept": [{"at": ["1,2", "3,4"], "reason": "a # b"}]})

    def test_every_baseline_parses(self):
        for p in judge.BASELINES.glob("*.json"):
            base = judge.read_baseline(p.stem)
            self.assertIn("checks", base, p.name)


if __name__ == "__main__":
    unittest.main()
