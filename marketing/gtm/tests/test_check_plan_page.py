from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "check_plan_page.py"


def state_page(body: str, ev: dict | None = None, off: list | None = None) -> str:
    state = {"body": body, "ev": ev or {}, "off": off or []}
    data = json.dumps(state).replace("<", "\\u003c")
    return f'<html><body><script type="application/json" id="state">{data}</script></body></html>'


class PlanPageChecks(unittest.TestCase):
    def run_check(self, page: str, *args: str, brief: str | None = None) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.html"
            path.write_text(page, encoding="utf-8")
            extra = list(args)
            if brief is not None:
                bpath = Path(tmp) / "brief.txt"
                bpath.write_text(brief, encoding="utf-8")
                extra += ["--brief", str(bpath)]
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path), "--start", "2026-12-01", *extra],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_clean_page_passes(self) -> None:
        result = self.run_check("<p>The first email goes out Mon, Dec 7. The sale ends Mon, Jan 18.</p>")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_ad_blocked_class_names_fail(self) -> None:
        for markup in ('<span class="pill c-ad">x</span>', "<i class='promo'>x</i>", '<b className="ad_slot">x</b>'):
            with self.subTest(markup=markup):
                result = self.run_check(markup)
                self.assertEqual(result.returncode, 1)
                self.assertIn("ad blockers", result.stdout)

    def test_weekday_across_the_year_boundary(self) -> None:
        self.assertEqual(self.run_check("<p>Mon, Jan 18 is the last day.</p>").returncode, 0)
        wrong = self.run_check("<p>Sun, Jan 18 is the last day.</p>")
        self.assertEqual(wrong.returncode, 1)
        self.assertIn("wrong weekday", wrong.stdout)

    def test_ap_style_dates_are_checked(self) -> None:
        result = self.run_check("<p>It ships Monday, Dec. 8.</p>")
        self.assertEqual(result.returncode, 1)
        self.assertIn("wrong weekday", result.stdout)

    def test_email_on_a_no_email_day_fails(self) -> None:
        page = state_page("<p>Plan.</p>", ev={"2026-12-29": [["c-free", "Sale email"]]}, off=["2026-12-29"])
        result = self.run_check(page)
        self.assertEqual(result.returncode, 1)
        self.assertIn("no-email day", result.stdout)

    def test_placeholder_fails(self) -> None:
        result = self.run_check("<p>A normal day brings in [number to fill from last month].</p>")
        self.assertEqual(result.returncode, 1)
        self.assertIn("placeholder", result.stdout)

    def test_brief_matches_whole_words_only(self) -> None:
        result = self.run_check("<p>Team leads meet Monday.</p>", brief="Paid ads | ads\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("brief item not on the page", result.stdout)

    def test_brief_section_anchor(self) -> None:
        page = '<section id="paid"><h2>Paid tests</h2><p>Meta ads run.</p></section><p>Other ads.</p>'
        self.assertEqual(self.run_check(page, brief="Paid ads | Meta | paid\n").returncode, 0)
        missing = self.run_check(page, brief="Search | Sam | search\n")
        self.assertEqual(missing.returncode, 1)
        self.assertIn("has no section", missing.stdout)

    def test_research_note_fails_but_first_person_only_warns(self) -> None:
        note = self.run_check("<p>What I did not check: the counts.</p>")
        self.assertEqual(note.returncode, 1)
        quote = self.run_check('<p>"I found it useful," one reader said.</p>')
        self.assertEqual(quote.returncode, 0)
        self.assertIn("WARN", quote.stdout)


    def test_markdown_tables_and_headings_are_not_long_sentences(self) -> None:
        page = (
            "## Who the launch is for\n\n"
            "Paid members come first. They upgrade the most.\n\n"
            "| Date | What happens | Owner | Status |\n|---|---|---|---|\n"
            + "".join(f"| Mon, Dec {d} | Send the reminder email to members | Dana | Proposed |\n" for d in (7, 14, 21, 28))
            + "\n**Does the new email beat the old one?** We read it in March.\n"
        )
        result = self.run_check(page)
        self.assertNotIn("long sentence", result.stdout)

    def test_short_sentences_can_hide_what_changed(self) -> None:
        for sample in ("We added **3,400 net**. Tests bring that to 4,200.",
                       state_page("<p>We gained <b>370</b> net last month.</p><p>This takes us to 600.</p>")):
            with self.subTest(sample=sample):
                result = self.run_check(sample)
                self.assertEqual(result.returncode, 0, result.stdout)
                self.assertIn("name what changed", result.stdout)
                self.assertIn("ending total", result.stdout)

    def test_preserve_units_and_rates(self) -> None:
        text = ("We added 300 net memberships in May. The campaign brings us to 800 members. "
                "That brings us to 1.2% of the market. The order takes us to $2,000.")
        result = self.run_check(text)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn("WARN", result.stdout)

    def test_stage_used_in_place_of_an_explanation(self) -> None:
        for title in ("## Sales took off at checkout.", "<h1>Our breakthrough came during onboarding.</h1>"):
            self.assertIn("Name the action", self.run_check(title).stdout)
        for text in ("<h1>Shoppers chose monthly payments at checkout.</h1>",
                     "Sales took off at checkout after we introduced monthly payments."):
            self.assertNotIn("Name the action", self.run_check(text).stdout)

    def test_unresolved_editor_note(self) -> None:
        self.assertIn("editing instruction", self.run_check("Pricing wording needs reconciliation.").stdout)

    def test_sentence_wrapped_across_lines_still_counts(self) -> None:
        words = " ".join(["word"] * 15)
        result = self.run_check(f"<p>{words}\n{words}.</p>")
        self.assertIn("long sentence (30 words)", result.stdout)


if __name__ == "__main__":
    unittest.main()
