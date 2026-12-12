"""Procurement record navigation and CSV invariants; no live source access."""
import csv
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from idaho_public_projects.dashboard import HTML, write
from idaho_public_projects.record_details import DETAIL_HTML, PROJECT_LINKS_JS, RECORD_VIEW_JS


class ProjectDetailTests(unittest.TestCase):
    def test_generator_includes_the_local_record_page(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "index.html"
            write(target)
            self.assertEqual(target.read_text(), HTML)
            self.assertEqual((target.parent / "project.html").read_text(), DETAIL_HTML)
        self.assertIn("project.html?id=", HTML)
        self.assertIn("RecordView.fields(get('all-fields')", DETAIL_HTML)
        self.assertIn("record.bidders||[]", DETAIL_HTML)
        self.assertIn("Procurement planning target", DETAIL_HTML)

    @unittest.skipUnless(shutil.which("node"), "Node is needed for record-link fixtures")
    def test_canonical_listing_is_retained_when_event_url_is_signed(self):
        check = r'''
const assert=require('node:assert/strict');
const stored={id:'boise-1',source:'City of Boise',url:'https://bids.sciquest.com/apps/Router/PublicEvent?CustomerOrg=CityofBoise',details_url:'https://app01.jaggaer.com/apps/Router/ViewSourcingEvent?AuthToken=temporary'};
const before=JSON.stringify(stored),links=projectEvidence(stored);
assert.equal(links.length,1);assert.equal(links[0].kind,'listing');assert.equal(links[0].url,stored.url);assert.equal(JSON.stringify(stored),before);
assert.equal(projectEvidence({source:'Idaho DPW',url:'https://dpw.idaho.gov/file.pdf',details_url:'https://dpw.idaho.gov/file.pdf'})[0].label,'Official report');
assert.equal(projectEvidence({source:'ACHD',url:'https://procurement.opengov.com/portal/achdidaho/projects/123',details_url:'https://procurement.opengov.com/portal/achdidaho/projects/123'})[0].kind,'record');
assert.equal(projectEvidence({source:'Idaho Purchasing',url:'https://purchasing.idaho.gov/open-and-future-solicitations/'})[0].kind,'listing');
assert.equal(projectEvidence({url:'javascript:alert(1)'}).length,0);
'''
        result = subprocess.run(["node", "-e", RECORD_VIEW_JS + PROJECT_LINKS_JS + check], capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)

    @unittest.skipUnless(shutil.which("node"), "Node is needed for CSV fixtures")
    def test_csv_exports_every_matching_id_in_order_and_shields_formulas(self):
        evidence = HTML[HTML.index("function mountainTimestamp"):HTML.index("function filteredRows")]
        export = HTML[HTML.index("function csvCell"):HTML.index("function downloadFilteredCsv")]
        fixture = [{"id": f"record-{i}", "title": "=FORMULA()" if i == 0 else f"Record {i}", "source": "Idaho Purchasing"} for i in range(503)]
        invocation = "console.log(JSON.stringify(exportRowsCsv(" + json.dumps(fixture) + ", '2026-12-12T00:00:00Z')))"
        result = subprocess.run(["node", "-e", RECORD_VIEW_JS + evidence + export + invocation], capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = list(csv.DictReader(io.StringIO(json.loads(result.stdout))))
        self.assertEqual([row["Stable ID"] for row in rows], [row["id"] for row in fixture])
        self.assertEqual(rows[0]["Title"], "'=FORMULA()")
        self.assertEqual(rows[-1]["Recorded date type"], "Date not recorded")
