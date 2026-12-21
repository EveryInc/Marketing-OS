# Building a plan page

Use this to build any plan, strategy or campaign page that a budget owner reads to decide or
act. The goal is a first published version the owner does not have to fix. A plan that needs
dozens of republishes to reach the basics failed this procedure, not the owner's patience.

`../../../foundation/marketing-os/references/decision-pages.md` says what a good page looks like. This file says how to build one.

Apply these steps within the requested scope. For a revision, start from the current
saved page, comments and overrides. Compare the result with that version using the
[handoff review](../../../foundation/marketing-os/references/handoff-review.md).
Keep existing sections, design and navigation unless a requested change affects them.

## 1. Before the first draft

1. **Write the brief inventory.** List every item the owner asked for, in their words, with
   the date they said it and where. Include later rulings and corrections. Save it next to
   the page as a plain list, one item per line, with the words that must appear on the page
   for that item (see the format in `scripts/check_plan_page.py`).
2. **Give every item a home.** For each item, name its location and any requested owner,
   dates or calendar treatment. An item with no home is the most common failure: the owner reads
   a missing section as a missing part of the campaign.
3. **Write the fact sheet.** Every number the page will use, with its date and source:
   current customer counts, prices, budgets, decided items. Use the latest count. Check the
   team's own channels for a newer number before computing one.
4. **Read the owner's past edits.** Diff their saved versions of earlier pages against what
   was written for them. Write the patterns down as rules, with one before-and-after example
   each. Their edited lines are the target voice.
5. **Read the last campaign and the research.** List what each says to do. Every lesson either
   shapes a section or is named as set aside, with the reason.
6. **Find out what already exists.** Before planning a part, check what the company already
   sells in that area, what has already been sent or launched, and what the people who own
   the decision have already said about it. A plan that proposes a new product where one
   exists, or re-announces an offer that is already out, reads as a plan for a different
   company.
7. **Mark what depends on someone else.** For each part, write down whether it needs a
   decision the owner cannot make alone, or a change to the product. Say so on the page, next
   to that part, and raise it with the owner before the page is shared. A cheap test should
   need neither: prefer the version that uses what already exists, such as a discount code on
   a current plan instead of a new plan.

## 2. Draft the whole plan at once

- **Build the skeleton for every inventory item first,** then fill it in. Never publish a page
  where one part is polished and another part of the brief is missing.
- **Keep one schedule as data.** The calendar and every dated line on every tab come from it.
  Two places that type the same date by hand will disagree. Compute every date and
  weekday with a script from that schedule, never by hand, and mark each date confirmed
  (with its source) or proposed.
- **For a full campaign brief, check** who it is for, what they get, the line they read, the
  goal, how it is measured with the bar set in advance, the owner and the date.
- **When commissioned,** match each email, ad and post to the calendar.
- **Keep research notes off the page.** "What I did not check," tool names, channel names and
  who said what at a meeting go in a research record linked at the bottom.

## 3. Review before the first publish

Run `../../../foundation/marketing-os/references/handoff-review.md` before the owner sees
anything. For a plan, the discipline lens also checks that each lesson from the last
campaign is used as a hypothesis with its evidence strength, or set aside with the
reason, and that test design, tracking readiness and unit economics are met before money
moves.

## 4. Before every publish

1. Run `python3 scripts/check_plan_page.py <page> --start <first day> --brief <inventory> --terms <private terms>`.
   Fix errors and review warnings, including unnamed quantities. Run on the text the
   reader sees after saved edits. The script cannot verify comprehension or approval.
2. Run the checklist at the end of `../../../foundation/marketing-os/references/decision-pages.md`.
3. Read the live page first and build on the owner's latest save. Do not publish while the
   owner is editing.
4. Make one publish per request. Batch the changes; every publish reloads the owner's page.

## 5. After the owner edits, or finds a gap

Follow `../../../craft/editing/references/compound-from-edits.md`. A gap the owner finds
calls for a check. Correct the page when authorized, then propose the check or rule as a
learning candidate. Promote it only through
`../../../foundation/marketing-os/references/learning-loop.md`.
