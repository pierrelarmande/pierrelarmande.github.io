"""Tests for the publication page generator."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_publications as up

RECORD = {
    "title_s": ["A *test* title."],
    "authFullName_s": ["Jane Doe", "Pierre Larmande"],
    "producedDateY_i": 2025,
    "docType_s": "ART",
    "doiId_s": "10.1000/x_1",
    "journalTitle_s": "Journal",
}


class UpdatePublicationsTest(unittest.TestCase):
    """Formatting, deduplication and ordering."""

    def test_citation_escapes_text_and_links_doi(self) -> None:
        """Markdown characters are escaped and the DOI is linked."""
        text = up.citation(RECORD)
        self.assertIn("**Pierre Larmande**", text)
        self.assertIn(r"*A \*test\* title*", text)
        self.assertIn("(https://doi.org/10.1000/x_1)", text)

    def test_escape_strips_html_tags(self) -> None:
        """Tags found in HAL titles are removed."""
        self.assertEqual(up.escape("the <i>cis</i> code"), "the cis code")

    def test_deduplicate_keeps_the_record_with_a_doi(self) -> None:
        """A copy without DOI is dropped."""
        copy = {k: v for k, v in RECORD.items() if k != "doiId_s"}
        self.assertEqual(up.deduplicate([copy, RECORD]), [RECORD])

    def test_render_orders_years(self) -> None:
        """Manual entries are merged, newest year first."""
        page = up.render([RECORD], [{"year": 2026, "citation": "Manual"}])
        self.assertLess(page.index("## 2026"), page.index("## 2025"))

    def test_render_drops_manual_entry_known_to_hal(self) -> None:
        """A manual entry with a DOI found in HAL is not repeated."""
        page = up.render([RECORD], [{"year": 2025, "citation": "Old 10.1000/X_1"}])
        self.assertNotIn("Old", page)


if __name__ == "__main__":
    unittest.main()
