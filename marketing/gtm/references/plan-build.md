# Building a plan page

Use this to build any plan, strategy or campaign page that a budget owner reads to decide or
act. The goal is a first published version the owner does not have to fix. A plan that needs
dozens of republishes to reach the basics failed this procedure, not the owner's patience.

`../../../foundation/marketing-os/references/decision-pages.md` says what a good page looks like. This file says how to build one.

## 1. Before the first draft

1. **Write the brief inventory.** List every item the owner asked for, in their words, with
   the date they said it and where. Include later rulings and corrections. Save it next to
   the page as a plain list, one item per line, with the words that must appear on the page
   for that item (see the format in `scripts/check_plan_page.py`).
2. **Give every item a home.** For each item, name the tab or section, its calendar color,
   its owner and its dates. An item with no home is the most common failure: the owner reads
   a missing section as a missing part of the campaign.
3. **Write the fact sheet.** Every number the page will use, with its date and source:
   current customer counts, prices, budgets, decided items. Use the latest count. Check the
   team's own channels for a newer number before computing one.
4. **Read the owner's past edits.** Diff their saved versions of earlier pages against what
   was written for them. Write the patterns down as rules, with one before-and-after example
   each. Their edited lines are the target voice.
5. **Read the last campaign and the research.** List what each says to do. Every lesson either
   shapes a section or is named as set aside, with the reason.

## 2. Draft the whole plan at once

- **Build the skeleton for every inventory item first,** then fill it in. Never publish a page
  where one part is polished and another part of the brief is missing.
- **Keep one schedule as data.** The calendar and every dated line on every tab come from it.
  Two places that type the same date by hand will disagree.
- **Give every block the same parts:** who it is for, what they get, the line they read, the
  goal, how it is measured with the bar set in advance, the owner and the date.
- **Write every email, ad and post the calendar names.** A date with no copy is not planned.
- **Keep research notes off the page.** "What I did not check," tool names, channel names and
  who said what at a meeting go in a research record linked at the bottom.

## 3. Review before the first publish

Run a document review with separate lenses before the owner sees anything. With Compound
Engineering, use `ce-doc-review`. Without it, run each lens yourself, one at a time:

- **Brief coverage:** every inventory item has its home and is complete.
- **Coherence:** dates, counts and prices match across every tab and the calendar.
- **Research:** the page uses what the research found, and does not contradict it.
- **Last campaign:** what worked last time shapes this plan.
- **This skill:** test design, tracking readiness and unit economics are met before money moves.
- **Writing:** the page passes `../../../foundation/marketing-os/references/decision-pages.md`.

Fix what the review finds, then publish. A review run after the owner finds the gaps is too late.

## 4. Before every publish

1. Run `python3 scripts/check_plan_page.py <page> --brief <inventory> --terms <internal names>`.
   Publish only with zero errors.
2. Run the checklist at the end of `../../../foundation/marketing-os/references/decision-pages.md`.
3. Read the live page first and build on the owner's latest save. Do not publish while the
   owner is editing.
4. Make one publish per request. Batch the changes; every publish reloads the owner's page.

## 5. After the owner edits

1. Diff their save against your last version. List each change and the pattern behind it.
2. Add each new pattern to the rules: here or in `../../../foundation/marketing-os/references/decision-pages.md` if it holds for any company,
   in the project's own rules if it does not, kept in a file the host loads at the start of
   every session, never in a document someone must remember to open.
3. Treat the owner's lines as fixed unless a request is about them.

## 6. When the owner finds a gap

Treat it as a failure of this procedure. Find the step that should have caught it, add a check
to `scripts/check_plan_page.py` or a line to this file, and add an eval case. Then fix the page.
