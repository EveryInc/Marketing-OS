# Pages a decision-maker reads

Read this before you write or edit anything a person reads to decide or act: a plan,
strategy or campaign page, a one-pager, a brief, a deck, a calendar, a dashboard, or an
email sent for approval. Clarity comes first. Everything else on this page serves it.

These rules govern the lines you write. Lines and terms the owner wrote or ruled, and
campaign and franchise names, stay exactly as ruled (see
`../../../craft/editing/references/compound-from-edits.md`). When the operator profile
(`operator-context.md`) sets a reading level or a stricter rule, it wins.

## 0. Open on the insight, and label every offer

1. **The top of the page states the insight with its data,** then who the customers are,
   then how the campaign works. It never opens on a summary or on internal labels.
2. **Every offer block says who it is for, what they get, the line they read, and the
   goal.** Write the customer's actual line, not a description of it. State a discount as
   a percent off the full price.

## 1. Write so a newcomer can follow it on the first read

1. **Use short, common words.** Say "use" not "leverage", "buy" not "convert", "people
   who pay" not "paid subs" the first time.
2. **Keep one thought together.** Cut padding. Keep the words that explain the result.
3. **Write every line as a full sentence.** It needs a subject and a verb. Short labels
   are allowed only on pills, dates, buttons and table headers.
4. **Explain everything.** Assume the reader knows nothing about the project. If they
   would ask "what's that?", explain it in plain words or cut it.
5. **Give each group or step its own sentence, and say what happens to it.** Never
   list groups after a dash or a "Then" and leave the reader to work out the rest.

## 2. Don't reference things the reader doesn't know

1. **Say the fact, date it, and link its source.** Write "We had N paying customers on
   [date]", not "per the weekly report". Put the source in a link under the block, never
   in the body or in a pill.
2. **Leave out internal names.** No tool names, dashboards, data vendors, channel
   names, doc titles, codenames or "so-and-so's draft" in the body text.
3. **Leave out shorthand.** No bare counts like "the 33", nicknames like "warm lists",
   or terms you made up. Write what they mean instead.
4. **Name a person only when the reader must act with them.** "Ask the approver to
   approve the price" is useful. "The approver's idea" is not.

## 3. Make charts, numbers and pills plain

1. **Every chart says what it shows in one plain sentence.** Each value carries its
   unit, for example "3 sales for every 1,000 emails". Explain any colors or outlines.
2. **Every pill names a customer, an offer or a goal in words.** Write "Goal: X paying
   customers by [date], up from Y today", not "Y to X paid". A pill is never a source.
3. **Explain the comparison.** Give the metric, period, baseline or target, and
   implication. Say what a rate divides by what. Distinguish people, views and actions.
   Separate gross additions, losses, net change and ending total. Reconcile the math.
4. **Label the evidence.** Separate observed results from goals, forecasts and
   commitments. Give the expected result and the gap without requiring arithmetic.
   Name the assumption that matters most and whether it has been tested or secured.

## 4. Get the facts right before writing them

0. **Use the latest dated count.** A number labeled "today" comes from the latest count,
   not from a strategy baseline or an older document.

1. **Look for a recent count before computing your own.** The team may already have
   a better number. Use it or say why yours differs.
2. **Count people at a company by work email and by personal email.** A work-email
   count alone misses many readers.
3. **Separate sales from growth.** Upgrades and cancellations do not add customers.
4. **Put the offer, the price and who pays in the first sales email.** A team price
   must cost less than what one person pays in the same sale.

## 5. Cover the whole brief

1. **List every item in the owner's brief before you build.** Check each item in the requested
   location. Preserve the agreed format and exclusions.
2. **Keep one schedule.** Every date on the page and the calendar comes from it, so two
   tabs cannot disagree.
3. **When the brief includes campaign copy,** match each asset to its calendar entry.

## 6. Respect the owner's edits

1. **Build every change on the owner's latest saved page.**
2. **Never change a line the owner wrote or edited** unless the request is about it.
3. **Don't publish while the owner is editing.** A publish wipes unsaved edits. Wait for
   the owner to say the page is saved.
4. **Keep a visual swap local.** Publish only if authorized. Verify the saved result.

## 7. Keep every part visible

1. **Never name a class or id after ads.** Ad blockers hide anything called `ad`, `ads`,
   `c-ad`, `sponsor`, `banner` or `promo`. A reader with a blocker sees a plan with no ads in it.

## Check before publishing

Read the page as someone who has never heard of the project.

- [ ] A newcomer could follow every line (or the operator profile's reading level): short words, short sentences, one idea each
- [ ] Every line is a full sentence, except pills, dates, buttons and headers
- [ ] Nothing is explained by a tool, doc, channel, codename or person the reader doesn't know
- [ ] No shorthand or made-up terms remain
- [ ] Every chart and pill says in plain words what it means
- [ ] Results, targets and forecasts are distinct. A reader can state the gap and its consequence
- [ ] Every requested item appears in its intended location without unrequested changes
- [ ] Every date matches the one schedule, and all commissioned copy matches its entry
- [ ] For a plan page, `marketing/gtm/scripts/check_plan_page.py` passes with zero errors
- [ ] None of the owner's lines changed
