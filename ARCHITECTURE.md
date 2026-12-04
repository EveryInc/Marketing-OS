# MarketingOS — Workflow Architecture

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

Five files declare a skill `name`: the front door (`SKILL.md`) and the four workflows.
A plugin install lists the four workflows. A copy of the repository lists the front door
on hosts that read only the top `SKILL.md` of a folder, such as Claude Code, and all five
on hosts that search subfolders. Every other `SKILL.md` is a file those five load. It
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

---

## Maintaining MarketingOS

### How the workflows work together

These are independent entry points, not four mandatory stages. The foundation coordinates
them for larger projects using one approved brief or decision record. Each uses the same
[learning protocol](foundation/marketing-os/references/compound-workflows.md): make,
review, capture a supported correction, apply it to fresh work, and check the result.

The theoretical foundation and specialist guidance remain intact.
`strategy/compound-marketing` stays available as the legacy end-to-end coordinator;
existing specialist paths and saved run records continue to work.

### Install details and release checks

There are two ways to install, described in the README: the Claude Code plugin, which
lists the four workflows, and a copy of the whole repository, which lists the front door
(`SKILL.md`). Pick one; doing both lists the workflows twice. Either way, keep the
repository whole: a workflow folder copied on its own cannot find the shared files it
loads. Paths written from the repository root, such as `craft/copywriting/SKILL.md`,
resolve from this folder, not from the user's project. Other `SKILL.md` files load
through the workflows; they are not installed on their own.

Git is needed for the copy install and for release checks. Python 3.10+ is needed only
for release checks and packaging. From the repository root:

```sh
python3 scripts/validate_release.py
python3 scripts/validate_release.py --zip dist/every-marketing-os.zip
```

Before a release, also check every line of every release file against your own list of
names that must stay private. Keep that list outside this repository:

```sh
python3 scripts/validate_release.py --private-terms /path/to/private-terms.txt --all-files
```

The ZIP includes the complete release candidate and excludes ignored private notes,
local integration settings, and generated output. Untracked, nonignored additions are
included, so review the candidate before publishing. Checks cover local references,
JSON, public entry metadata, and selected privacy patterns; they do not certify the
absence of sensitive material or prove better marketing outcomes.

Slack, Notion, Google Drive, Kit, and specialist reviewers are optional host capabilities,
not bundled connections. Without them, use supplied sources, identify missing evidence,
and continue independent work. Product scaffolds remain explicitly unfinished.

Routing regression scenarios live in [workflows/evals/routing-cases.json](workflows/evals/routing-cases.json).
They complement the foundation smoke cases; synthetic checks do not establish market results.

### Repository map

The four public workflows use these six supporting families. A brand's own voice, positioning and
audiences are not in this repo. The brand keeps them privately, and the operator profile
says where.

1. **foundation/** — The marketing doctrine, canon, operating frameworks,
   collaboration rules, and native-document editing protocol
2. **strategy/** — Compound Marketing, Compound Brand, messaging architecture,
   measurable program briefs, and executive one-pagers
3. **craft/** — Verbal identity, art direction, generated video, copywriting, Compound Copywriting,
   editing, naming, PR,
   social, email, web, and long-form execution
4. **launches/** — The canonical launch process, launch calendar, brief, GTM strategy,
   claims clearance, wireframing, email flows, and three launch tiers, each using the
   channel skills listed under Launches below
5. **marketing-science/** — Research, audience archetypes, brand equity, messaging
   evidence, attribution, Fame Score, cohort economics, and results compounding
6. **marketing/** — Integrated GTM planning that turns approved strategy, sources, and
   campaign decisions into executable artifacts

Optional historical cases live in `docs/cases/`. Skills never load them by default.

### What belongs in MarketingOS

MarketingOS stores reusable methods: how to turn context into strategy, execute a
launch, build a GTM plan or recurring program, measure the result, and compound the
learning.

It does not store active roadmaps, launch briefs, campaign concepts, current rosters,
temporary claims, prices, budgets, embargoes, or project calendars. Durable positioning
and voice live in the brand's private profile, and only after they have been ruled as canon.

Project work can change the OS when the operator explicitly makes the learning a standard,
the pattern succeeds across multiple relevant projects, or unusually strong evidence
supports a bounded rule. Otherwise the learning stays with the project or in an optional
case.

### What is finished

The four-workflow interface organizes existing capabilities; it does not establish new
performance claims or promote unfinished specialist skills to production-ready status.

Ready for structured use:

- Audience, positioning, voice, and brand-architecture methods
- Evidence-led research, competitive auditing, and positioning matrices
- Compound Brand strategy through verbal identity and art direction
- Messaging architecture, proof standards, and evidence banks
- Canonical launch planning, GTM strategy, claims clearance, and channel production
- Program briefs with owners, costs, conversion paths, and investment gates
- PR and Instagram planning tied to authority and audience growth
- Executive one-pagers for 10- to 15-minute leadership reviews
- Marketing measurement across sourced audience growth, cohorts, CAC, LTV:CAC, a fame
  score, authority, and demand for services
- Compounding from the operator's edits and from campaign results without importing project
  details into unrelated work
- Optional marketing pods that run research, operations, production, QA, and measurement
  as bounded agent roles while the operator keeps strategic and creative control
- A Compound Marketing golden path with decision records, run records, cross-stage
  fidelity checks, and an explicit proof standard
- Compound Copywriting beta that interviews incomplete briefs, routes by persuasion job,
  selects one copywriter review lens, turns human edits into bounded project instructions,
  and tests transfer while preserving human creative control

Still in development:

- Product-specific positioning and voice where source documents have not been ruled
- Several execution-channel skills that remain explicit scaffolding
- More forward tests and comparative evaluations
- Live Compound Copywriting baselines and transfer evidence across comparable copy tasks
- Live data integrations for repeatable quarterly reporting
- A prospective comparable second run and independent teammate rerun required for a
  publishable compounding claim

The two recorded cases, a brand book and a GTM plan, are retrospective baselines. They pass the
structural record checks and intentionally report `proof_ready: false`; neither recorded
enough prospective evidence to prove compounding.

Files marked `## To do` are scaffolding, not authoritative product or channel guidance.
