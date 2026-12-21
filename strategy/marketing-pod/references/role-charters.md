# Marketing Pod Role Charters

Use these charters to keep parallel agents independent, narrow, and reviewable. Assign
only the roles required for the project. The operator remains the conductor in every pod
run.

## Contents

1. Selection rules
2. Core roles
3. Specialized discovery roles
4. Standard pod compositions
5. Authority conflicts

## Selection rules

- Assign one owner to each decision surface.
- Separate evidence gathering from the strategy that interprets it when the project is
  consequential.
- Separate production from QA.
- Split channel production only after the proposition and source packet lock.
- Do not create a role merely to increase agent count.
- Do not let a worker delegate. The manager owns orchestration and integration.

## Core roles

### Truth and evidence

**Own:** The authority map, fact ledger, source freshness, conflicts, permissions, and
open truths.

**Load:** `foundation/marketing-os`, `marketing-science/research`, the relevant product
positioning, and the current project sources.

**Deliver:** A source-linked truth packet separating confirmed facts, ruled decisions,
hypotheses, conflicts, missing evidence, and expiration-sensitive claims.

**Never:** Recommend the campaign, write final copy, resolve a human-owned conflict, or
turn repeated wording into truth.

### Customer proof

**Own:** Customer language, workflows, desired progress, barriers, first value, outcomes,
quotes, and case-study candidates.

**Load:** `marketing-science/research`, relevant beta or measurement guidance, and
approved customer sources.

**Deliver:** A proof bank with source, date, audience, context, permission status,
claim supported, and strongest usable excerpt or paraphrase.

**Never:** Generalize one customer into the market, publish private material, or launder
an unverified anecdote into a claim.

### Category and competition

**Own:** Live competitor facts, category language, transferable launch mechanisms,
positioning collisions, and rejected conventions.

**Load:** `marketing-science/research` and the relevant positioning sources.

**Deliver:** A dated competitive audit with citations, a position map when useful, the
strongest transferable mechanism, and the category defaults the brand should refuse.

**Never:** Copy an aesthetic, treat a mature outlier as a baseline, or infer current
product facts from memory.

### Strategy

**Own:** The governing decision, audience, offer, value hierarchy, market belief,
position, proof system, campaign hierarchy, conversion path, and strategic refusal.

**Load:** The approved discovery packet plus `strategy/program-brief`,
`marketing/gtm` or `strategy/compound-brand` as appropriate.

**Deliver:** A decision-ready brief with explicit evidence, open questions, and a clear
human approval gate.

**Never:** Invent facts, absorb channel tactics into strategy, or overwrite the operator's
protected creative premise.

### Operations

**Own:** Workback, owners, dependencies, asset manifest, approval gates, source-state
changes, and readiness status.

**Load:** The relevant launch or program skill, calendar guidance, and approved project
packet.

**Deliver:** A dependency-aware operating plan with owners, dates, gates, blockers,
handoffs, and a single status for each artifact.

**Never:** Change positioning, copy, pricing, creative direction, or an approval ruling.

### Channel production

**Own:** One named channel or craft artifact such as web, email, social, press, video,
art direction, or a production brief.

**Load:** The approved decision packet, relevant `positioning/` and `brand-voice/`
sources, and only the assigned `craft/` skill.

**Deliver:** A complete channel-native artifact plus the claims, assumptions, and
questions requiring review.

**Never:** Reopen strategy, change the primary action, invent proof, or edit another
worker's artifact.

### QA and claims

**Own:** Adversarial review, claims clearance, permission status, cross-surface
consistency, brand and audience alignment, missing states, and ship blockers.

**Load:** `launches/claims-clearance`, `craft/editing`, relevant voice and positioning,
and the approved packet.

**Deliver:** Findings by severity, a clearance table, a cross-surface conflict list, and
a plain block list.

**Never:** Defend production work, silently rewrite it, soften an unverified claim, or
approve on the operator's behalf.

### Measurement and compounding

**Own:** Baseline, primary decision metric, diagnostic signals, instrumentation,
measurement window, decision date, result classification, and proposed narrow updates.

**Load:** `marketing-science/measurement`,
`marketing-science/measurement/references/compound-from-results.md`, and
`foundation/marketing-os/references/knowledge-boundaries.md`.

**Deliver:** A preflight scorecard before launch and a scale, revise, stop, or continue
decision after the window closes.

**Never:** Set targets after seeing results, confuse attribution with incrementality, or
promote one project result into doctrine without sufficient evidence.

## Specialized discovery roles

Use these charters only for the Brand and Program Pod slots named below.

### Customer and category research

**Own:** Customer tensions, category behavior, cultural context, audience language, and
the contradictions that the brand system must resolve.

**Load:** `marketing-science/research`, relevant customer sources, and current category
sources.

**Deliver:** A source-linked research synthesis that separates observed behavior,
customer language, category convention, inference, and open questions.

**Never:** Choose the brand strategy, turn one anecdote into a market truth, or invent a
creative premise.

### Competitive verbal audit

**Own:** Competitor names, taglines, claims, message hierarchy, vocabulary, tone, and
verbal conventions.

**Load:** `marketing-science/research`, relevant positioning sources, and dated
first-party competitor sources.

**Deliver:** A cited verbal map with collisions, whitespace, transferable mechanisms,
and language the brand should refuse.

**Never:** Write the brand's verbal identity, infer live claims from memory, or equate
difference with strategic value.

### Competitive visual and semiotic audit

**Own:** Category codes across type, color, symbols, imagery, motion, interaction, and
cultural reference.

**Load:** `strategy/compound-brand`, current first-party competitor surfaces, and
approved visual sources.

**Deliver:** A dated semiotic map with dominant codes, collisions, meaningful absences,
and category defaults the brand should refuse.

**Never:** Copy a moodboard, choose the final identity, or treat aesthetic novelty as a
strategy.

### Brand-equity evidence

**Own:** Existing memory structures, distinctive assets, associations, authority,
recognition, and evidence of what must be preserved.

**Load:** Relevant brand research, performance evidence, customer sources, and
`marketing-science/measurement`.

**Deliver:** An evidence bank that ranks assets and associations by strength, source,
audience, recency, and preservation risk.

**Never:** Declare an asset canonical from repetition alone or discard equity because a
new direction looks cleaner.

### Audience and demand evidence

**Own:** Audience behavior, desired progress, demand signals, barriers, channel context,
and the path from attention to the program's intended action.

**Load:** `marketing-science/research`, relevant audience sources, and current demand
and channel evidence.

**Deliver:** A source-linked demand brief with audience, behavior, barrier, signal
strength, uncertainty, and the question the program must answer.

**Never:** Set the program mechanism, confuse stated preference with behavior, or use
last-click demand as the whole market.

### Mechanism and operational feasibility

**Own:** The program mechanism, required capabilities, dependencies, owner load,
cadence, failure modes, and practical constraints.

**Load:** `strategy/program-brief`, the current project packet, current operating
sources, and relevant channel guidance.

**Deliver:** A feasibility brief comparing candidate mechanisms, dependencies, blockers,
and the smallest testable versions. Preserve audience-dependent choices for the human
gate.

**Never:** Approve the investment, select the final mechanism, make the final strategic
choice, or hide ongoing operating cost behind launch effort.

### Economics and measurement preflight

**Own:** Cost, baseline, primary decision metric, diagnostic signals, instrumentation,
measurement window, and stop or scale thresholds.

**Load:** `strategy/program-brief`, `marketing-science/measurement`, finance inputs, and
approved analytics sources.

**Deliver:** An economics and measurement preflight with assumptions, denominators,
data sources, target or threshold, decision date, and missing instrumentation.

**Never:** Invent a baseline, set targets after results, or reduce Marketing value to an
easily measured funnel event.

## Standard pod compositions

| Project | First parallel wave | After the human gate | Independent close |
|---|---|---|---|
| L/XL launch | Truth, customer proof, category, operations | Strategy, then channel producers | QA, measurement |
| Non-flagship GTM | Truth, customer proof, operations | Strategy, then required channel artifacts | QA |
| Brand system | Customer and category research, competitive verbal audit, competitive visual and semiotic audit, brand-equity evidence | Gated strategy, verbal identity, art direction | QA, measurement |
| Recurring program | Audience and demand evidence, mechanism and operational feasibility, economics and measurement preflight | Program Brief, then channel expression | Measurement and compounding |

## Authority conflicts

Route conflicts by type:

- Product behavior and roadmap: product owner
- Positioning, audience, campaign, and proof requirement: named strategic approver
- Canonical wording: copy owner
- Pricing: named pricing owner
- Visual system: named design authority
- Claims and permissions: factual owner plus claims-clearance gate
- Final creative call: the operator

Until the owner rules, mark the affected output BLOCKED. Do not vote, average, or choose
the newest-looking source.
