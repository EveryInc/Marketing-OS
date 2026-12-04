---
title: Partner-facing co-brand pages
date: 2026-12-04
tags: [co-brand, partners, brand-marks, handoff]
---

# Partner-facing co-brand pages

## Problem

An internal plan gets turned into a page the partner will see. Three things go wrong:

- Internal material leaks onto the page: count disputes, open internal debates, who has not
  approved yet, private quotes from 1:1s, and comparisons with competitors.
- The partner's mark gets recreated or pulled from an aggregator, because the official file
  could not be downloaded in time.
- The partner's side of each ask is written as fact when it is our guess.

## Rules

1. **Strip before styling.** List what the internal plan holds that the partner should not
   see, cut it, and tell the owner exactly what was cut. Paid counts and revenue-adjacent
   numbers count as internal unless the owner says otherwise.
2. **Marks follow `official-company-marks-in-thesis-website-tiles.md`.** Use the owner's
   brand file and the partner's official kit. Many press kits limit their logos to
   editorial use, so check the kit's terms before using the mark on a sales or partnership
   page. If the file or the permission is missing, name the partner in plain text and say so.
3. **Label the partner's benefit as our view.** A column like "What the partner gets" is a
   proposal until the partner agrees. Put "(our view)" in the header.
4. **Keep sources inline, with partner-safe labels.** Calls the partner was on can be named.
   Internal reports are cited as the company's internal numbers, with the date.
5. **Write the page brief for the page, not the plan.** The plan's brief includes internal
   items that a partner page omits on purpose. Run `check_plan_page.py` with a brief for
   this page so a deliberate cut doesn't show up as a missing item.

## Checks that ran

`check_plan_page.py` (with a page brief), an AI-tells pass, the house style pass (Oxford
commas, title-case H1, bold first-mention names), and the handoff-review lenses, including a
render at 400px in both themes and a check for horizontal scroll.
