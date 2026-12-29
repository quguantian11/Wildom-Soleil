"""Public checks use aggregate counts, bibliographic metadata and test fixtures only."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

from corpus import __version__
from corpus.preflight import CHECKS, LAYERS, USES, check, main

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def fixture():
    row = read("corpus/example.json")[0]
    row.update(checks=dict.fromkeys(CHECKS, True), permitted=["display"],
               review=dict(reviewer="TEST-A", date="2026-12-29",
                           evidence_id="TEST-E", approval_id="TEST-R"))
    return row


class TestCorpus(unittest.TestCase):
    def test_closed_even_when_complete(self):
        for use in USES:
            row = dict(fixture(), request=use, permitted=[use])
            self.assertEqual(check([row]), [dict(row=1, state="human_review",
                                                reasons=[], released=False)])

    def test_missing_evidence(self):
        for field in fixture():
            row = fixture()
            del row[field]
            self.assertEqual(check([row])[0]["state"], "hold", field)
        for key in CHECKS:
            for value in (1, False, None, "true", []):
                row = fixture()
                row["checks"][key] = value
                self.assertIn("pending_checks", check([row])[0]["reasons"])

    def test_signatures(self):
        for key in fixture()["review"]:
            for val in ("\u3000\t", "\u200b", None, False, 7, []):
                row = fixture()
                row["review"][key] = val
                self.assertIn("missing_review", check([row])[0]["reasons"])
        row = fixture()
        row["review"]["date"] = "2026-02-30"
        self.assertEqual(check([row])[0]["state"], "hold")

    def test_invalid_inputs(self):
        for kind in ("generated", "user_chat", "withdrawn", "assessment", "unknown"):
            self.assertIn("wrong_kind", check([dict(fixture(), kind=kind)])[0]["reasons"])
        for bad in (None, {}, [], False, ["unknown"], ["display", {}], "display"):
            self.assertEqual(check([dict(fixture(), permitted=bad)])[0]["state"], "hold")
        for bad in ("unknown", None, [], {}, 1):
            self.assertEqual(check([dict(fixture(), request=bad)])[0]["state"], "hold")
        for bad in (None, 89, [], "test", {"id": []}):
            self.assertEqual(check([bad])[0]["state"], "hold")
        self.assertIn("outside_scope", check(read("corpus/example.json"))[0]["reasons"])

    def test_no_field_leakage(self):
        result = check([dict(fixture(), text="private-example", released=True)])
        self.assertIn("unexpected_fields", result[0]["reasons"])
        self.assertNotIn("private-example", json.dumps(result))
        self.assertFalse(result[0]["released"])

    def test_both_duplicates_held(self):
        self.assertTrue(all("duplicate_id" in r["reasons"] for r in check([fixture(), fixture()])))

    def test_cli(self):
        for raw, status in [('[]', 2), ('[{"id":"a","id":"b"}]', 2), ('[', 2),
                            ('[false]', 1), (json.dumps([fixture()]), 0)]:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "input.json"
                path.write_text(raw, encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(main([str(path)]), status)

    def test_totals(self):
        data = read("docs/verification.json")
        self.assertEqual(data["corpus_version"], __version__)
        index = data["chinese_index"]
        self.assertEqual(index["unique_ids"], sum(index["review_queue"].values()))
        self.assertEqual(index["unique_ids"], index["matched_spans"])
        self.assertLessEqual(index["covered_han_characters"], index["han_characters"])
        batch = data["first_batch"]
        self.assertEqual(set(batch["layers"]), set(LAYERS))
        for group in ["layers", "checks_by_source"]:
            self.assertEqual(sum(batch[group].values()), batch["count"])
        self.assertEqual(batch["released"], 0)
        self.assertEqual(batch["trained"], 0)
        self.assertFalse(data["live_retrieval_enabled"])
        self.assertEqual(data["public_edition"]["approved_quotes"], 0)

    def test_public_catalog(self):
        rows = read("docs/catalog.json")
        self.assertEqual(len(rows), read("docs/verification.json")["public_edition"]["bibliographic_entries"])
        self.assertEqual(len({r["title"] for r in rows}), len(rows))
        for row in rows:
            self.assertEqual(set(row), {"title", "collection", "url", "note", "status", "retrieval_enabled"})
            self.assertIs(row["retrieval_enabled"], False)
            if row["url"]:
                url = urlsplit(row["url"])
                self.assertEqual(url.scheme, "https")
                self.assertIn(url.netloc, {"siddharthasintent.org",
                                           "www.khenposodargye.org", "khenposodargye.org"})
        for name in ("web/app.js", "WISDOM-offline.html"):
            text = (ROOT / name).read_text(encoding="utf-8")
            marker = "const catalog="
            self.assertEqual(text.count(marker), 1)
            embedded, _ = json.JSONDecoder().raw_decode(text.split(marker, 1)[1])
            self.assertEqual(embedded, rows)
            self.assertNotIn("card.verse", text)
            self.assertNotIn("/api/quotes/random", text)


if __name__ == "__main__":
    unittest.main()
