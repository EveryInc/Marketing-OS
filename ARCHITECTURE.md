# Marketing OS — Workflow Architecture

## Public interface

Marketing OS (`foundation/marketing-os`) selects one of four workflows. Direct specialist
requests remain valid; the user need not learn the internal folder taxonomy.

| Public entry | Canonical implementation and supporting skills |
|---|---|
| `workflows/compound-strategy` | Compound Brand's strategy phases, positioning, research, audiences, messaging architecture, program briefs, executive summaries |
| `workflows/compound-gtm` | `marketing/gtm`, launch tiers, channel planning, lifecycle, calendars, measurement |
| `workflows/compound-copywriting` | `craft/compound-copywriting`, channel craft, editing, copywriter reviewers |
| `workflows/compound-art-direction` | `craft/art-direction`, visual systems, production tools, visual QA |

The workflow files hold entry-stage and ownership rules. They read existing implementations
instead of copying them. All four share
`foundation/marketing-os/references/compound-workflows.md`, the existing learning loop,
knowledge boundaries, and proof standard. Research and measurement serve all four.

`strategy/compound-marketing` remains the compatibility entry and substantial-run
coordinator behind Marketing OS. `strategy/compound-brand` remains a full-brand mode
that connects Strategy, verbal identity, and Art Direction. Neither is a fifth public
workflow. Existing paths, private run directories, and stable decision IDs are preserved.

Load the root as context when called from a specialist; route only when the user asks the
root to select work. This prevents root-to-workflow-to-root recursion.

## What a host lists

Five files declare a skill `name`, so a host lists five entries: the front door
(`SKILL.md`) and the four workflows. Every other `SKILL.md` is a file those five load. It
has no YAML metadata, and its first line under the title says what it is for. Paths do not
change when a skill is listed or loaded, so saved links and run records keep working.
`scripts/validate_release.py` fails if any other `SKILL.md` declares a name, and
`scripts/test_validate_release.py` checks that every `SKILL.md` can be reached by links from
the front door. The Claude Code plugin manifest, `.claude-plugin/plugin.json`, lists only the four
workflows, so a plugin install shows four skills. The front door stays for the git clone
install, where a host lists the top `SKILL.md` of the folder. `.claude-plugin/marketplace.json`
lets anyone add this repository as a plugin source.

Every skill loads `foundation/marketing-os` as its root dependency.
Additional dependencies are listed below, grouped by category.

---

## Skill file structure

Only the five public entries use YAML `name` and `description` metadata. Specialists are
heading-first files with no YAML metadata. Do not add metadata to a specialist; route to it
from a workflow instead.

```
# [Title]

[Concise purpose and scope; only the five public entries have YAML metadata before this heading.]

## When to invoke

- [Bullet list of trigger conditions, situations, and trigger phrases.]
- [Detailed invocation guidance belongs here when needed.]

## [Body sections specific to this skill]

[Content varies by skill type: audience model, voice rules, structural anatomy,
reference file descriptions, orchestration logic, cadence, etc. Section names and
count are not fixed — use whatever sections the skill needs.]

## Dependencies

- `skill/path` (loaded dynamically or always)
- `skill/path/{relevant brand}` (loaded dynamically)

## Quick checklist

[Checkbox list as the operational close. This section is last.]

- [ ] Item one
- [ ] Item two
```

Use concise, distinct discovery descriptions. Avoid a fixed set of body headings for
short public entries; the legacy layout above remains a useful specialist convention.

**Legacy specialist section ordering:**
- `## When to invoke` is always near the top, directly after the intro paragraph
- `## Dependencies` is always near the bottom, before the checklist
- `## Quick checklist` is always last

---

## Foundation

    foundation/marketing-os
      (no dependencies — this is the root)
      Enforces knowledge boundaries:
        - reusable operating doctrine in skills
        - durable, ruled brand and product canon in positioning and voice
        - current project facts outside the repository
        - optional cases under docs/cases, never loaded by default

## Brand Voice

A brand's own voice and positioning live in that brand's private workspace, not in this
public repo. The operator profile's private source map names where they are (see
`foundation/marketing-os/references/operator-context.md`). Below, `brand-voice/{relevant brand}`
and `positioning/{relevant brand}` mean those private files. A blank
[brand profile](foundation/marketing-os/templates/brand-profile.md) and
[operator profile](foundation/marketing-os/templates/operator-profile.md) show what to fill in.

A brand-voice file loads:
  - foundation/marketing-os (the voice OS)

## Positioning

A positioning file loads:
  - foundation/marketing-os
  - marketing-science/archetyping
  - marketing-science/research

## Strategy

    strategy/compound-marketing
      - foundation/marketing-os
      - foundation/marketing-os/references/golden-path.md
      - foundation/marketing-os/references/collaboration.md
      - foundation/marketing-os/references/knowledge-boundaries.md
      - foundation/marketing-os/references/learning-loop.md (when evidence may compound)
      - strategy/program-brief, marketing/gtm, or strategy/one-pager
        (selected dynamically after strategy approval)
      - craft/editing and marketing-science/measurement (during closeout)
      Carries one governed decision record from context through strategy, market action,
      and learning. Optional pod guidance is subordinate to this path.

    strategy/compound-brand
      - foundation/marketing-os
      - marketing-science/research
      - marketing-science/archetyping
      - marketing-science/brand-equity
      - craft/verbal-identity
      - craft/art-direction
      Orchestrates gated phases:
        1. Strategic foundation
        2. Brand character
        3. Optional equity modeling
        4. Verbal identity
        5. Art direction

    strategy/messaging-architecture
      - foundation/marketing-os
      - positioning/{relevant product}
      - brand-voice/{relevant product}

    strategy/one-pager
      - foundation/marketing-os
      - positioning/{source brand}
      - brand-voice/{source brand}

    strategy/program-brief
      - foundation/marketing-os
      - marketing-science/measurement
      - positioning/{relevant brand}

    strategy/marketing-pod
      - foundation/marketing-os
      - foundation/marketing-os/references/collaboration.md
      - foundation/marketing-os/references/knowledge-boundaries.md
      - strategy/program-brief or strategy/compound-brand (selected dynamically)
      - launches/launch-brief (L/XL only) and marketing/gtm
      - marketing-science/research
      - marketing-science/measurement
      - launches/claims-clearance
      - positioning/{relevant brand}, brand-voice/{relevant brand}, and assigned craft skills
      Orchestrates role-bounded agent waves while the operator remains the manager.
      Workers never delegate, and pod maturity is measured by accepted work and review burden.

## Marketing

    marketing/gtm
      - foundation/marketing-os
      - parent-brand positioning (private, outside this repo)
      - marketing-science/archetyping
      - marketing-science/research
      - marketing-science/measurement
      - craft/editing
      - launches/launch-brief and launches/canonical-process.md (L/XL only)
      - launches/claims-clearance
      Canonical GTM entry for flagship, standard, scoped-revision, drumbeat, and social modes.

    marketing/performance  (beta draft; not finalized until one campaign has run through it)
      - foundation/marketing-os
      - marketing/gtm
      - marketing-science/measurement
      - marketing-science/research
      - craft/compound-copywriting and craft/art-direction (ad concepts, when in scope)
      Paid acquisition specialist under Compound GTM: ceiling and chain, tracking
      preflight, test design, campaign tracker, and readout. Not a fifth public workflow.

## Craft

### Core craft (not channel-specific)

    craft/verbal-identity
      - foundation/marketing-os
      - strategy/compound-brand
      - marketing-science/archetyping
      - brand-voice/{relevant brand}
      - positioning/{relevant brand}

    craft/art-direction
      - foundation/marketing-os
      - strategy/compound-brand
      - craft/verbal-identity
      - marketing-science/research
      - marketing-science/archetyping
      - marketing-science/brand-equity (only for explicit equity evaluation)
      - positioning/{relevant brand}
      - brand-voice/{relevant brand}

    craft/genai-video
      - foundation/marketing-os
      - craft/compound-copywriting (video treatments)
      - craft/art-direction
      - launches/claims-clearance (before a public release)
      Generated-footage ads and short films: plates, takes, voice, lip sync, code
      edit, measured checks, notes rounds, cost, and the production log.

    craft/copywriting
      - foundation/marketing-os
      - brand-voice/{relevant brand}
      - positioning/{relevant brand}

    craft/compound-copywriting
      - foundation/marketing-os
      - craft/copywriting
      - craft/copywriting-interview (when the brief is incomplete)
      - craft/copywriting-concept (when the creative approach is open)
      - one job-matched reviewer: copywriting-ogilvy, copywriting-wieden,
        copywriting-halbert, or copywriting-robinson
      - craft/editing
      - brand-voice/{relevant brand}
      - positioning/{relevant brand}
      - the relevant channel skill
      Orchestrates Orient → Interview if needed → Brief → Route → Concept → Draft →
      Review → Finalize. One reviewer is selected from the copy's primary persuasion job,
      not its channel. When meaningful human edits exist, it adds Judge → Learn → Test →
      Repeat; durable doctrine still requires a fresh transfer test and the Marketing OS
      promotion gate.

    craft/copywriting-interview
      - craft/compound-copywriting
      Establishes only the missing parts of a commercial copy brief.

    craft/copywriting-concept
      - craft/copywriting
      - brand-voice/{relevant brand}
      - positioning/{relevant brand}
      Develops distinct creative mechanisms from one verified proposition.

    craft/copywriting-ogilvy
    craft/copywriting-wieden
    craft/copywriting-halbert
    craft/copywriting-robinson
      Job-specific critical lenses. They review through documented practitioner
      principles and never imitate the named copywriter's prose.

    craft/performance-copywriting
      - foundation/marketing-os
      - craft/copywriting
      - craft/copywriting-halbert
      - craft/editing
      - marketing-science/measurement
      Writes and reviews paid-response ad lines and their landing echoes. Grades each
      rule by evidence and sizes tests to traffic before variants are written.

    craft/editing
      - foundation/marketing-os
      - brand-voice/{relevant brand}

    craft/naming
      - foundation/marketing-os
      - marketing-science/archetyping
      - brand-voice/{relevant brand}

### Email

All email skills load:
  - foundation/marketing-os
  - brand-voice/{relevant brand}
  - positioning/{relevant brand}
  - craft/copywriting
  - craft/editing

    craft/email/current-subscriber
    craft/email/paid-user
    craft/email/churned-user
    craft/email/prospect
    craft/email/transactional

### Social

All social skills load:
  - foundation/marketing-os
  - brand-voice/{relevant brand}
  - positioning/{relevant brand}
  - craft/copywriting
  - craft/editing

    craft/social/linkedin-post
    craft/social/x-post
    craft/social/threads-post
    craft/social/bluesky-post
    craft/social/instagram-post
    craft/social/substack-note

### Web

All web skills load:
  - foundation/marketing-os
  - brand-voice/{relevant brand}
  - positioning/{relevant brand}
  - craft/copywriting
  - craft/editing

    craft/web/landing-page
    craft/web/product-page
    craft/web/homepage
    craft/web/blog-post

### Press

    craft/press-comms
    craft/pr-check
      - craft/press-comms
      - launches/claims-clearance
      - foundation/marketing-os
      - brand-voice/{relevant brand}
      - positioning/{relevant brand}
      - craft/copywriting
      - craft/editing

### Long-form

All long-form skills load:
  - foundation/marketing-os
  - brand-voice/{relevant brand}
  - positioning/{relevant brand}
  - craft/copywriting
  - craft/editing

    craft/long-form/byline
    craft/long-form/thought-leadership

## Launches

All launch skills load:
  - foundation/marketing-os
  - positioning/{relevant product}
  - brand-voice/{relevant product}
  - strategy/messaging-architecture

Each tier orchestrates a specific set of craft skills:

    launches/improvement-launch
      Orchestrates:
        - craft/email/current-subscriber
        - craft/email/paid-user
        - craft/social/linkedin-post
        - craft/social/x-post

    launches/feature-launch
      Orchestrates:
        - craft/email/current-subscriber
        - craft/email/paid-user
        - craft/email/churned-user
        - craft/social/linkedin-post
        - craft/social/x-post
        - craft/social/threads-post
        - craft/web/product-page

    launches/new-product-launch
      Orchestrates:
        - marketing/gtm
        - craft/email/current-subscriber
        - craft/email/paid-user
        - craft/email/churned-user
        - craft/email/prospect
        - craft/social/linkedin-post
        - craft/social/x-post
        - craft/social/threads-post
        - craft/social/bluesky-post
        - craft/social/instagram-post
        - craft/web/landing-page
        - craft/web/product-page
        - craft/press-comms
        - craft/long-form/byline
        - craft/long-form/thought-leadership


    launches/marketing-launch-workflow
      The end-to-end launch execution layer. Sits on top of the three tier
      skills and adds the actual deliverable sequence, web copy workflow,
      design brief flow, and approval process.
      Additional dependencies:
        - launches/improvement-launch
        - launches/feature-launch
        - launches/new-product-launch
      Orchestrates all craft skills from the tier skills above, plus:
        - craft/web/homepage
        - craft/web/landing-page
      References:
        - references/workback-templates.md
        - references/deliverable-templates.md
        - references/web-copy-workflow.md

### Launch Architecture Skillset (L/XL flagship process)

All generate from launches/canonical-process.md — the single versioned source for the
flagship process. When the canon and a skill disagree, the canon wins and the skill
gets fixed.

    launches/canonical-process.md
      (reference, not a skill — the ruled process, versioned with a changelog)

    launches/launch-calendar
      - launches/canonical-process.md (always)
      (the date engine: work-back, collision rule, meeting schedule, burn-down seeds)

    launches/notion-launch-scaffold
      - launches/canonical-process.md (always)
      - launches/launch-calendar (dates in)
      - launches/launch-brief (Week 1 content in)

    launches/launch-brief
      - launches/canonical-process.md (always)
      - marketing-science/archetyping
      - marketing-science/research
      - positioning/{relevant product}

    launches/codex-gut-check
      - launches/canonical-process.md (always)
      - parent-brand positioning (private, outside this repo)
      - positioning/{relevant product}
      - brand-voice/{relevant product}
      - marketing-science/archetyping

    launches/claims-clearance
      - launches/canonical-process.md (always)

    launches/wireframe-from-copy
      - launches/canonical-process.md (always)
      - brand-voice/{relevant product}
      - launches/claims-clearance (receives the flag inventory)

    launches/launch-email-flows
      - launches/canonical-process.md (always)
      - brand-voice/{relevant product}
      - launches/claims-clearance (clearance table in)

## Marketing Science

    marketing-science/research
      - foundation/marketing-os

    marketing-science/archetyping
      - foundation/marketing-os

    marketing-science/brand-equity
      - foundation/marketing-os
      (theoretical skill, anchored in Aaker/Keller/etc.)

    marketing-science/messaging
      - foundation/marketing-os
      - strategy/messaging-architecture (cross-referenced: the message house /
        audience-proposition matrix upstream — the audience-section schema
        operationalizes the per-target section format, it does not duplicate it)
      - marketing-science/research (project evidence, competitive audits, and
        synthesis methodology it draws proof from)
      (the audience-section schema and project evidence-bank standard)

    marketing-science/measurement
      - foundation/marketing-os
      - marketing-science/brand-equity
      (subscriber acquisition, cohorts, fame, authority, decision gates, and
      compounding from results)

## Non-dependency: Project Cases

`docs/cases/` is never part of the dependency graph. A case may preserve necessary
historical evidence, but no `SKILL.md` may load it by default or treat it as current
project guidance.
