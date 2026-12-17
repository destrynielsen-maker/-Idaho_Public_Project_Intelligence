"""CM/GC submittals stay separate from construction bids, bidders and awards."""
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from idaho_public_projects import feeds, pipeline
from idaho_public_projects.collectors import dpw
from idaho_public_projects.dashboard import HTML


HEADER = """<h3>Construction Manager/General Contractor Services</h3><table>
<tr><th>Submission Date</th><th>Project Number</th><th>Project Name</th></tr>"""
RFQ = "https://dpw.idaho.gov/wp-content/uploads/2026/11/26603-RFQ-CMGC.pdf"
ADDENDUM = "https://dpw.idaho.gov/wp-content/uploads/2026/12/26603-CMGC-Addendum-1.pdf"
BOISE = f"""<tr><td>01-05-27</td><td>26603</td>
<td><a href="{RFQ}">Boise Cemetery Expansion, Boise, Idaho</a>
<a href="{ADDENDUM}">Addendum 1</a></td></tr>"""
LEWISTON = """<tr><td>01-14-27</td><td>22602</td><td>
<a href="https://example.invalid/public">Veterans Hone Expansion and Remodel, Lewiston, Idaho</a></td></tr>"""
OTHER = """<h3>Design-Build Opportunities</h3><table>
<tr><td>01-05-27</td><td>99999</td><td>Other scope</td></tr></table>"""


def services(*rows):
    return dpw.parse_html(HEADER + "".join(rows) + "</table>" + OTHER, require_cmgc=True)


class CMGCServices(unittest.TestCase):
    def test_separate_section_identity_evidence_and_dates(self):
        boise, lewiston = services(BOISE, BOISE, LEWISTON)
        self.assertEqual((boise.url, boise.details_url), (RFQ, ADDENDUM))
        self.assertEqual(boise.title, "Boise Cemetery Expansion, Boise, Idaho")
        self.assertEqual((boise.due_date, boise.solicitation_type), ("2027-01-05", "RFQ"))
        self.assertEqual((lewiston.url, lewiston.details_url, lewiston.due_date), (dpw.URL, "", "2027-01-14"))
        self.assertIn("Hone", lewiston.title)
        revised = services(BOISE.replace("01-05-27", "01-09-27").replace("Expansion", "Expansion Phase I"))[0]
        self.assertEqual(boise.id, revised.id)
        self.assertNotEqual(boise.id, lewiston.id)
        for row in (boise, lewiston):
            self.assertEqual((row.stage, row.bidders, row.estimated_value), ("CMGC_SOLICITATION", [], None))
            self.assertIn("Proposal deadline", row.description)
        for bad in ("https://example.invalid/test.pdf", RFQ+"?token=hidden", RFQ.replace("26603", "26600")):
            restricted = services(BOISE.replace(RFQ, bad))[0]
            self.assertEqual((restricted.url, restricted.details_url), (dpw.URL, ""))

    def test_missing_changed_conflicting_or_empty(self):
        self.assertEqual(services("<tr><td>No RFQs are available at this time.</td></tr>"), [])
        for html in (OTHER, "<h3>" + dpw.CMGC + "</h3>" + OTHER,
                     HEADER.replace("Submission Date", "Award Date") + BOISE + "</table>",
                     HEADER + BOISE.replace("01-05-27", "TBD") + "</table>",
                     HEADER + BOISE + BOISE.replace("01-05-27", "01-06-27") + "</table>"):
            with self.assertRaises(ValueError):
                dpw.parse_html(html, require_cmgc=True)

    def test_replay_retention_and_deadline_are_not_awards(self):
        with TemporaryDirectory() as tmp, patch.object(pipeline, "COLLECTORS", [("Idaho DPW", dpw.collect)]):
            target = Path(tmp) / "records.json"
            original = HEADER + BOISE + "</table>"
            next_listing = HEADER + LEWISTON + "</table>"
            with patch.object(dpw, "http_get", side_effect=[original, original.replace("01-05-27", "01-09-27"),
                                                           TimeoutError("unavailable"), OTHER, next_listing]), patch.object(
                pipeline, "_now", side_effect=["2026-12-17T08:00:00+00:00", "2026-12-18T08:00:00+00:00",
                                              "2027-01-10T01:00:00+00:00", "2027-01-10T08:00:00+00:00",
                                              "2027-01-10T09:00:00+00:00"]
            ):
                first, _ = pipeline.run(target)
                target.write_text(json.dumps(first))
                replay, _ = pipeline.run(target)
                self.assertEqual(len(replay["opportunities"]), 1)
                row = replay["opportunities"][0]
                self.assertEqual(row["first_seen"], first["generated_at"])
                self.assertEqual(row["due_date"], "2027-01-09")
                target.write_text(json.dumps(replay))
                failed, health = pipeline.run(target)
                self.assertEqual(health["collector_status"][0]["status"], "ERROR")
                self.assertEqual(failed["opportunities"], [row])
                missing, health = pipeline.run(target)
                self.assertEqual(health["collector_status"][0]["status"], "ERROR")
                self.assertEqual(missing["opportunities"], [row])
                expired, _ = pipeline.run(target)
                previous = next(item for item in expired["opportunities"] if item["id"] == row["id"])
                self.assertEqual(previous, {**row, "status": "DEADLINE_PASSED"})
                self.assertFalse(feeds._active(previous))

    @unittest.skipUnless(shutil.which("node"), "Dashboard filter check requires Node")
    def test_expired_proposal_is_neither_open_nor_a_result(self):
        script = HTML[HTML.index("function isOpen"):HTML.index("function treasureValley")]
        script += HTML[HTML.index("function stageEvidence"):HTML.index("function amountEvidence")]
        script += """
        const row = {source:'Idaho DPW',stage:'CMGC_SOLICITATION',status:'LISTED'};
        const assert = require('node:assert/strict');
        assert.ok(isOpen(row) && !isResult(row));
        row.status = 'DEADLINE_PASSED';
        assert.ok(!isOpen(row) && !isResult(row));
        assert.match(stageEvidence(row), /deadline passed/);
        """
        subprocess.run(["node"], input=script, text=True, check=True, timeout=10)

    @unittest.skipUnless(os.getenv("GITHUB_HEAD_REF") == "collector/dpw-cmgc-procurement", "Hosted source acceptance")
    def test_official_controls_on_release_branch(self):
        old = json.loads(Path("public/data/opportunities.json").read_bytes())["opportunities"]
        dpw_ids = {r["id"] for r in old if r["source"] == "Idaho DPW"}
        first = dpw.collect()
        self.assertEqual(len(first), len({r.id for r in first}))
        controls = {r.solicitation_number: r for r in first if r.stage == "CMGC_SOLICITATION"}
        self.assertEqual({n: p.due_date for n, p in controls.items()}, {"26603": "2027-01-05", "22602": "2027-01-14"})
        self.assertEqual((controls["26603"].url, controls["26603"].details_url), (RFQ, ADDENDUM))
        self.assertEqual(controls["22602"].url, dpw.URL)
        self.assertEqual({r.id for r in first if r.stage != "CMGC_SOLICITATION"} - dpw_ids, set())
        self.assertEqual(len(first), 106)
        self.assertEqual(first, dpw.collect())
        with TemporaryDirectory() as tmp, patch.object(pipeline, "COLLECTORS", [("Idaho DPW", lambda: first)]):
            root = Path(tmp)
            payload, health = pipeline.run(Path("data/opportunities.json"))
            self.assertEqual(health["collector_status"][0]["status"], "OK")
            rows = {r["id"]: r for r in payload["opportunities"]}
            self.assertEqual(len(rows), len(old)+2)
            for saved in old:
                self.assertEqual(rows[saved["id"]]["first_seen"], saved["first_seen"])
                self.assertEqual(rows[saved["id"]]["bidders"], saved["bidders"])
            feeds.write_all(payload["opportunities"], root, "https://example.invalid/")
            def guids(feed):
                return {node.text for node in ElementTree.parse(root / feed).findall("channel/item/guid")}
            additions = {r.id for r in controls.values()}
            self.assertTrue(additions <= guids("all-public-projects.xml"))
            self.assertFalse(additions & guids("awards.xml"))
            self.assertIn(controls["26603"].id, guids("design-rfq.xml"))
            print("Verified", len(first), "DPW rows,", len(old), "retained,", len(rows), "total,", sorted(additions))
