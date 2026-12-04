---
module: marketing-science/measurement
date: 2026-12-03
problem_type: workflow_issue
component: development_workflow
severity: high
applies_when:
  - "A plan promises a partner, sponsor or show a measured result from a campaign"
  - "A plan proposes a holdout or split test on an email list"
  - "The conversion rate is low (a few percent or less) and the list is a few thousand people"
tags:
  - holdout
  - split-test
  - sample-size
  - partner-content
  - decision-gates
---

# Size the Test Before Promising a Result

## Context

A campaign plan promised a partner's video show a measured result: people targeted with the
partner's data would upgrade at a higher rate than a small held-out group. The design looked
sound. It was random, set before launch and judged on paid conversions.

It could not show a result. The list had a few thousand eligible people and an upgrade rate
of one to two percent over the window. With a 10% holdout, the campaign would have had to
nearly double the rate before the test could tell it from chance. Plausible lifts from
better targeting are far smaller. The show would have checked back to a "no clear
difference" that said nothing about the work.

## What went wrong

- The holdout share was picked by habit ("hold back a little so we don't lose reach"), not
  by sizing.
- The plan stated the metric before it stated the smallest lift the test could see.
- The comparison was named a holdout even though both groups got the launch. Only the
  targeting and copy differed.

## Fix

1. Before naming the metric, run `marketing-science/measurement/scripts/size_test.py` with
   the eligible count and the expected rate. Compare splits.
2. If the smallest lift the test can show is bigger than the lift you expect, change the
   design: an even split, a longer window, more people, or a narrower claim.
3. Write the bar into the plan before launch, in the reader's terms: "if the new group's rate
   is at least 1.5 times the other's, it worked; a smaller gap is a lead, not proof."
4. Say what happens after the read. The better version goes to everyone.
5. For a show or partner story, make every outcome usable: a lift is the story, and a
   clearly sized "no lift" is a lesson worth telling.

Public guidance agrees. Klaviyo's testing guide puts the typical detectable lift at 20 to
30% and needs about 9,800 people per group to see a 30% lift at a 2% rate
(https://www.klaviyo.com/blog/ab-testing-for-crm-optimization, checked 2026-12-03).
Oracle's control-group guide says to judge by purchases, not opens or clicks
(https://blogs.oracle.com/marketingcloud/post/universal-control-groups, checked 2026-12-03).

## Also found

The plan-page checker read Markdown tables and headings as one long sentence, and missed a
sentence end inside bold text. It now breaks at those lines and handles closing emphasis.
