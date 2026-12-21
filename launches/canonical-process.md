# The Flagship Launch Process — Canonical Reference

**Version 1.6 · December 4, 2026 · Owned by the head of marketing**

This file is the single source of truth for the flagship launch process. Every skill
in `launches/` that generates calendars, burn-downs, briefs, scaffolds, or gates derives
from this file and only this file. A shared process page or a team wiki copy is only a
view of this canon. When a copy disagrees with this file, this file wins and the copy
gets updated.

**v1.1 supersedes** the v1.0 reference embedded in the original launch-calendar skill.
Material corrections are listed in the changelog at the bottom. Do not generate from v1.0.

## Scope and tiers

This process covers **flagship (XL) and large (L) launches** — a new or majorly
repositioned product needing new (or refreshed) branding and a new website. Smaller
tiers are separate skills in this directory (`feature-launch`, `improvement-launch`)
and do not use this spine. If asked to compress this process for a smaller launch,
don't improvise: route to the right tier or ask the head of marketing.

The roles named below are the head of marketing (who runs this process), the project
owner, the product lead (GM), the CEO, the head of growth, the email reviewer, and the
design lead. Fill each role from the current roster. The operator profile (see
`foundation/marketing-os/references/operator-context.md`) names who holds each role.

An **L launch** may enter the spine mid-flight with the brand refreshed rather than
built or copy partially approved. The spine still applies; completed phases are marked
done with evidence, never skipped silently, and the remaining calendar is a work-back
from launch day starting at the first incomplete phase.

## The rules

1. **Gates for approval.** The head of marketing is a required yes at every gate.
   **The project owner owns the launch, with the GM of that product as co-ruler** — the
   two of them approve together at every gate, alongside the named product stakeholders.
   **The CEO approves at three gates: the foundation brief, the final website design, and
   Launch Week.** The head of growth approves at the foundation brief and the final
   website design. The CEO and head of growth checks are unchanged for L/XL; for S or M
   launches they may be lightened — route those tiers to their own skills.
2. **GTM runs in a separate workstream with check-ins.** Marketing and Growth stay read
   in and aligned. Two formal convergence points: kickoff (positioning/customer) and
   pre-build (site approach, launch video assets/brief). Never a marketing approval of
   the GTM plan.
3. **A gate not met means the next phase does not start.** A red light at the brand book
   presentation buys one more round, then re-present.
4. **The team's calendar entry and burn-down list exist from Week 1,** approved with
   the GMs, the project owner, and the head of growth — never stood up in Launch Week.
5. **Naming adds a week.** At least one week to finalize, realistically two; positioning
   and customer work run in parallel. The head of marketing leads naming alone; the GM,
   the project owner, and the CEO approve. Any live
   AI product on a candidate name disqualifies it; every availability claim requires a
   live search cited inline; "unverified" is not a status.
6. **GTM strategy precedes the channel plan.** The GTM plan must choose the primary
   customer, market belief, campaign platform, proof engine, first customer behavior,
   and dated success measures before it expands into dates and assets. Generate it with
   `marketing/gtm`. A brand line, emotional value proposition, activation instruction,
   or launch calendar is not a GTM strategy by itself.

## The eight-week spine

| Weeks | Phase | Gate at the end |
|---|---|---|
| (N1–N2) | Naming, only if needed | Name approved: GM, project owner, CEO |
| 1 | Foundation | Brief approved: head of marketing, project owner, stakeholders, **CEO**, head of growth |
| 2–4 | Brand build, three parallel tracks | Red / green: head of marketing, project owner, stakeholders |
| 5 | Codex/Claude bridge → brainstorm → wireframes → motion | Wireframes signed (stakeholders and head of marketing); head of growth sign-off #2; pricing targeted here |
| 5–6 | Full site design | Ships to builder within two weeks of green light |
| 6–7 | Build + QA; GTM plan locks one week before launch | Site staged |
| 8 | Launch Week, all hands, daily standups | Final design approved: head of marketing, project owner, stakeholders, **CEO**, head of growth; pricing hard-locked Monday |
| Post | Retro + sustain | — |

### Work-back math

Work back from launch day with real date arithmetic (a script, never mental math).
Week 8's Monday is the pricing hard lock — on the calendar unconditionally.
Week k Monday = Week 8 Monday − (8 − k) × 7 days. Naming weeks precede Week 1.
Gates land on the Friday of their gate week, labeled "(proposed)" until scheduled.
Show red-light slack (one–two weeks between green light and ship-to-build) explicitly —
never hide slack to make a tight date look achievable. If the date is closer than the
spine allows, lead with that.

### The early-week collision rule

If launch day falls on a **Monday or Tuesday**, the pricing hard lock and the
daily-standup runway collapse into launch day. Default handling: shift the all-hands
window to the **five business days ending on launch day**, with the pricing hard lock at
its start (the Monday of the prior week). Apply it without a pending flag.

## Phase checklists (the burn-down source)

Every item becomes a burn-down task with an owner, a deadline from the work-back, and a
note in the standard format (below).

### Week 1 — Foundation (owner: head of marketing unless noted)

- Confirm launch date and feature freeze with the product owner — the whole clock hangs on this. A soft date makes every artifact DRAFT.
- Subscriber lens: can all our subscribers use it? A "no" requires a strategy decision,
  not a footnote.
- Customer profile: one core psychographic or professional target, sub-targets allowed, laddering to one–two archetypes (Builder, Operator, Seeker, Executive)
- Why are we doing this, what defines success, how do we drive it
- Dream tweet and dream headline — verbatim and specific enough to score at the retro;
  the headline should validate the intended category belief or customer outcome
- Positioning and story: what we made, why we made it, who it's for
- Deep competitive audit — messaging, positioning, colors, and pricing
  (`marketing-science/research`)
- Name the pricing/offer owner — the project owner and the GM lock pricing, targeted for wireframe approval
- Naming phase if needed, per Rule 5
- Assemble the brief for approval: head of marketing, project owner, stakeholders, CEO, head of growth
- Stand up the team's calendar entry and sectioned burn-down (`notion-launch-scaffold` skill); approve with the GMs, the project owner, and the head of growth
- Place the CEO's three calendar holds now (brief, final web design, Launch Week) — in person is best when possible
- Hand the approved brief to the head of growth — the GTM framework begins with
  `marketing/gtm`, not a channel calendar

### Weeks 2–4 — Brand build (three parallel tracks)

- The head of marketing and the design lead write the Figma moodboard brief; hand off to the designer
- Designer builds the brand book: wordmark, brandmark, type hierarchy, colors, treatments, photography direction, illustration, logos, applications, systems
- Marketing builds the full brand doc: fleshed strategy and positioning, messaging, sample web copy R1, tone of voice, influencer/culture if relevant
- The head of growth builds the GTM framework and brief with `marketing/gtm` — the one-page
  strategy first, then the execution appendix (solo track)
- Cadence: weekly team standup; the head of marketing's design standups; weekly stakeholder approval
- Two GM/engineering touchpoints on the weekly update
- End of Week 4: red light / green light presentation (head of marketing, project owner, stakeholders)

### Week 5 — Codex/Claude bridge and website definition

- Feed Codex/Claude the full strategy doc + the parent brand's positioning and archetypes: gut-check positioning, inform high-conversion site copy, check customer alignment, brainstorm CTA and prompt copy against competitors (`codex-gut-check` skill)
- Finalize web copy off the pass (the AI-writing check and the house style check, both mandatory)
- Team brainstorm on the website — the wireframe phase; a few section mockups
  (`wireframe-from-copy` produces the annotated wireframe; generative Figma or Flora
  branches follow `craft/art-direction/references/agent-readable-production.md`)
- Motion and video needs surface from the brainstorm → motion brief + deliverables list;
  separate the branded launch film from the high-volume product-proof library and brief
  the motion lead earliest possible, maximum lead time
- Team approves the list; the head of growth approves only launch assets (launch video yes, site-only motion no)
- Head of growth sign-off #2: positioning in the copy, approach to site and brand, launch video assets/brief
- Wireframe sign-off: stakeholders on product, the head of marketing on marketing
- Pricing locked by the project owner and the GM — targeted here; if unlocked, the build continues with pricing as WIP
- Brand locked → third GM/engineering touchpoint: hand the brand to the product designer and GM for in-product application (theirs, not marketing's)

### Weeks 5–7 — Design and build

- Design the full website; ship to the builder within two weeks of green light
- Builder builds, one–two weeks; QA owner named, definition of done agreed at handoff
- Product designer and GM apply the brand in the app, from the locked brand book
- Measurement and KPIs locked in Growth's GTM plan, metrics included — Growth owns measurement
- The head of growth locks the GTM plan one week before launch: customer, campaign hierarchy,
  proof/seeding system, starter behavior, editorial role, video suite, measures, and owners
- The head of marketing builds the Marketing Launch Calendar — including retro and sustain — into the team's calendar

### Week 8 — Launch Week

- Pricing locked — hard deadline: the Monday of Launch Week (see collision rule)
- Daily standups through launch day, set by the head of marketing — all hands
- Master burn-down is the single source of truth — if it's not on the list, it doesn't exist
- Pre-launch influencer/affiliate plan live per the GTM plan (only if the launch has one);
  post-launch seeding is already scheduled so advocacy and use-case discovery do not end
  on launch day
- The CEO is pulled in: tweet, video, whatever the launch needs — in person when possible
- Final website design approved: head of marketing, project owner, stakeholders, CEO, head of growth
- Claims clearance pass on every launch surface (`claims-clearance` skill): every stat sourced, every logo permissioned, every price consistent — before anything ships
- Asset capture during launch — screenshots, product film, launch-day material; it's perishable
- Launch day: assets ship in sequence; live monitoring in Slack
- Reminder sends, Day 2–3: last-call/ICYMI email to non-openers and a Discord nudge,
  per the GTM plan. The second touch routinely performs on par with the first; it is a
  task with an owner, not an afterthought. The email reviewer's gate applies to the email.

### Post-launch

- Retro — always. Scored against the Week 1 success definition: dream tweet, dream headline, metrics
- Sustain per the GTM plan and Marketing Launch Calendar — flexes by launch
- Customer receipts, seeded-user evidence, and case studies feed the next acquisition
  cycle; proof targets are scored at the retro alongside business and brand outcomes
- Results enter the project record and `compound-from-results` review. Update this file
  only when the learning passes the repository's knowledge-boundary rules.

## The Notion scaffold standard

The `notion-launch-scaffold` skill implements this standard.

- **One calendar entry** in the team's calendar database per launch (Type: Product Launch,
  Date = launch day). The page body is: template buttons, then section headings, then one
  linked table view per section. No untitled duplicate views.
- **Tasks live in the team's shared task database**, linked via
  the Launch relation. Rows are the tasks: deleting a row deletes the task everywhere.
  Views are windows; remove views, never rows, to change what a page shows.
- **Sections** via the shared `Section` select: Brand + Strategy · Web Design + Build ·
  GTM · Influencer + Affiliate + PR · Launch Week · Post-Launch. Remove a section only
  when the approved brief does not require that workstream.
- **Every task carries:** an Owner (a real person; "TBD with [name]" in the note when
  genuinely undecided — never a silent blank), a Deadline from the work-back, and a
  **standard note**: `[Function tag] What it is. What it derives from /
  feeds. Open questions marked plainly.` Assumed owners and proposed dates are labeled
  as such in the note.
- **Section views filter on Section AND the Launch relation.** Known limitation: the
  Notion API cannot set relation filters on views (verified July 2026, three syntaxes),
  so the Launch filter is added manually in the UI per view and saved for everyone —
  the scaffold's final step is a checklist of exactly which views need it.
- Retroactively added tasks for completed work are marked with real status and evidence
  ("done per [name], [date]"), never fabricated as Not Started or silently Completed.

## Edge rules (rulings, not suggestions)

1. **When the timeline is pushed.** The push is called by the GM or the project owner. Meaningful
   product change: pause and hold a meeting on what's changing. Pure calendar slip: they
   tell the head of marketing, who pushes the date in the team's calendar. Brand/positioning phase:
   work continues. Web or final GTM phase: work may pause and switch if something else
   took the timeline. Re-baselining regenerates dates; it never compresses gates away.
2. **Pricing.** The project owner and the GM lock it. Target: the brainstorm/wireframe approval.
   If unlocked, the build continues with pricing as WIP. Hard deadline: the Monday of
   Launch Week, on the calendar unconditionally. Any price appearing on a launch surface
   before the lock is a claims-clearance flag.
3. **Naming.** Per Rule 5.
4. **Red light.** One more round; solve the reasons within a week if possible; budget
   one–two weeks before re-presenting. Show the slack on the calendar.
5. **Measurement.** Growth owns measurement and KPIs, locked inside the GTM plan.
   Marketing's retro scores against the Week 1 success definition.
6. **In-product brand.** The GM builds the app. Marketing connects with the GM and
   engineering twice during the brand build and once at brand lock; the product designer
   and GM incorporate the identity. Not marketing's workstream.

## The meeting set

| Meeting | When | Attendees | Required output |
|---|---|---|---|
| Launch kickoff | Week 1, day 1 | Full launch team | Calendar + burn-down stood up |
| Brief approval | End of Week 1 | Head of marketing, project owner, stakeholders, CEO, head of growth | Approved brief |
| Weekly team standup | Weeks 1–4 | Launch team | Updated burn-down |
| Design standups | Weeks 1–4, as the head of marketing sets | Head of marketing, design lead, designer | Design decisions |
| Stakeholder approval | Weeks 2–4, weekly | Head of marketing, project owner, stakeholders | Sign-off or notes |
| GM/eng touchpoints 1 & 2 | During brand build | Head of marketing, GM, engineering | Shared context |
| Red light / green light | End of Week 4 | Head of marketing, project owner, stakeholders | Green, or scoped red round |
| Website brainstorm | Week 5 | Full team | Wireframes + motion list |
| Wireframe sign-off | Week 5 | Stakeholders, head of marketing | Sign-off to design |
| GM/eng touchpoint 3 | At brand lock | Head of marketing, GM, product designer | Brand handed off |
| Twice-weekly standup | Weeks 5–7 | Launch team | Updated burn-down |
| Daily standup | Week 8 through launch | All hands | Burn-down burned |
| Final web design approval | Week 8 | Head of marketing, project owner, stakeholders, CEO, head of growth | Approved design |
| Retro | Post-launch | Head of marketing, head of growth, team | Learnings → this file |

## Roster rule

Collect every launch roster from current project reality. Never inherit people,
freelancers, or responsibilities from an earlier launch. Record the process owner,
project owner, product ruler, stakeholders, GTM owner, design lead, site builder, motion
and video owners, product designer, engineering owner, QA owner, and any specialist the
brief requires.

## Epistemic rules (non-negotiable, inherited by every launch skill)

- Fix the bar for "confirmed / verified / available" before generating and don't move it.
  A launch date is confirmed only by the product owner; a soft yes makes everything DRAFT.
- Never phrase a guess as a finding. Proposed dates, assumed owners, and inherited
  defaults are labeled as such in the artifacts themselves.
- Any claim about what exists or is available — names, domains, handles, stats, quotes,
  logos, competitor facts, prices — requires a live source cited inline or it doesn't ship.
- Lead with the real answer, including "this date doesn't work." A short true answer
  beats a complete-looking false one.
- Check every item the same way; name what wasn't covered instead of implying it passed.

## Skill registry

| Skill | Status | Role |
|---|---|---|
| launch-calendar | Active | Date engine: calendar, burn-down, meetings |
| marketing-science/research | Active | Week 1 competitive audit, source-linked |
| notion-launch-scaffold | Active | Builds the Notion standard above |
| codex-gut-check | Active | The Week 5 bridge |
| launch-brief | Active | Week 1 foundation generator |
| marketing/gtm | Active | Canonical market belief, campaign, proof, conversion, launch, and measurement strategy |
| claims-clearance | Active | Pre-ship verification gate |
| wireframe-from-copy | Active | Copy doc → annotated lo-fi wireframe |
| launch-email-flows | Active | Four-flow launch email pattern |
| AI-writing check, house style guide, editorial review | Active | Mandatory copy gates kept outside this repo, referenced not duplicated |
| marketing-outreach-emails | Active | If outreach is in the GTM plan |

## Changelog

**v1.6 — December 4, 2026**
- Replaced people's names with job titles.
- Replaced internal tool names with plain words.

**v1.5 — July 24, 2026**
- Removed project names, rosters, offers, and dated examples from the canonical process.
- Routed project results through knowledge-boundary review before they can change the
  reusable system.

**v1.4 — July 18, 2026**
- Added the full GTM strategy layer between the approved launch brief and channel
  execution. This doctrine now lives under the canonical `marketing/gtm` skill.
- Ruled that GTM must choose a primary customer, belief shift, campaign hierarchy, proof
  engine, first customer behavior, and dated measures before dates and assets.
- Added pre- and post-launch influencer seeding, editorial category education, customer
  receipts, and separate brand-film/product-proof video systems to the flagship process.
- Added the dream-headline stress test and proof-led launch standard.

**v1.3 — July 6, 2026**
- Added reminder sends (Day 2–3 email last-call + Discord nudge) to the Week 8
  checklist — adopted from an event-launch pattern ("Launch + Reminder"),
  which the product-launch canon previously lacked.
- Scaffold standard implemented in the team calendar's launch template.


**v1.2 — July 4, 2026**
- Confirmed: the head of marketing is a required yes at every gate; the CEO approves at
  three gates; the six-section structure; tier logic and mid-flight entry; the meeting set.
- One standing project owner, with the product GM as co-ruler, now approves every launch.
  This replaces guessing at project ownership for each launch.
- Collision rule confirmed; pending flag removed.
- Noted: the CEO and head of growth checks may lighten for S and M tiers (their own skills).


**v1.1 — July 4, 2026**
- Corrected the CEO's gates from two to three (foundation brief, final website design,
  Launch Week).
- Added the Notion scaffold standard (sections, task format, view rules, API limitation).
- Added the early-week collision rule with its pending-ruling status.
- Added L-tier mid-flight entry.
- Added claims clearance to the Week 8 checklist.
- Consolidated three diverged copies (a shared web page, a shared process doc, and the
  launch-calendar skill reference) into this single file; corrected the contradictory skill-status tables.

**v1.0 — July 2026.** Original process, set by the head of marketing, encoded in the
launch-calendar skill and a shared process page.
