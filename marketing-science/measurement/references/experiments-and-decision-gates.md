# Experiments and Decision Gates

Use a control only when the channel mechanics, scale, and sample can answer the question.

## Control-test basics

A control group does not receive the campaign. A treatment group does. The difference in
subscription or conversion rates estimates lift.

Credible designs include:

- Randomly assigning comparable partners to launch waves.
- Holding paid media away from a randomly selected audience.
- Comparing treated and untreated geographic markets only when the markets are genuinely
  comparable and the campaign is large enough.

A staggered rollout without randomization does not prove causality. Organic Instagram,
PR, podcasts, and small campaigns usually rely on attribution and cohort comparison.

Growth confirms control design and minimum sample size before launch.

## Holdouts

- Split at random, before launch. Never compare people who opted in with everyone else;
  they were already the keenest.
- Compare everyone assigned to the campaign, reached or not, with everyone held out.
  Comparing only the people a platform reached favors the platform.
- Compare rates, not counts. With an uneven split the bigger group always wins on counts.
- An even split reads fastest. An uneven split needs a bigger gap to clear chance.
- Set the bar before launch: the extra conversions needed, next to what the held-out group
  should produce over the window. If that gap is within chance at this size, say so, then
  widen the window, raise the budget or narrow the claim. Raising the budget needs the
  named budget approver.
- Size the test before you promise anyone a result, a partner or a show included. Run
  `scripts/size_test.py` with the eligible count and the expected rate. If the smallest lift
  it can show is bigger than the lift you expect, change the design first. At low
  conversion rates a small holdout often needs the campaign to nearly double the rate.
- When the two groups differ only in targeting or copy, both still get the launch. Call it
  a split test, not a holdout, so no one reads it as people left out of the launch.
- Judge by paid conversions, not opens or clicks.
- Keep the held-out group out of every channel in the test, not only the main one.
- Save each person's assignment on the customer record so results can be joined.

## Decision gates

### Scale

The program clears its primary target, attracts a healthy cohort or creates the declared
authority outcome, and the team can repeat it at a sustainable cost.

### Revise

The result is promising, but one identifiable problem requires another bounded test:
message, offer, partner mix, landing page, cadence, production, or cost.

### Stop

The program misses its target twice, produces weak subscriber quality, requires
unsustainable effort, or cannot state what another test would teach.

## Acquisition versus authority programs

- **Acquisition programs** lead with Marketing-sourced free subscribers, cohort quality,
  CAC, and LTV:CAC.
- **Brand and authority programs** receive a fixed cost and time horizon, a predeclared
  fame or authority outcome, and a subscriber or Consulting path.

Do not force an authority program to pretend it is direct response. Do not allow
"brand" to become an excuse for unlimited cost or undefined success.
