# Operator Context

Marketing OS is public and project-neutral. The person it works for, the operator, has
standards of their own: how they want to be addressed, how their pages read, how numbers
and sources appear, and what they have already corrected. Those standards live in a
private operator profile outside this repository. Load it before any other work.

## Where to look, in order

1. The path in the environment variable `MARKETING_OS_OPERATOR`.
2. The file operator.md in the hidden folder .marketing-os in the home directory.
3. The file operator.md in this checkout's .private folder, which git ignores.
4. Operator context the host already supplied, such as a loaded `CLAUDE.md` or project
   instructions.

If none exists, say once that no operator profile was found and continue with this
repository's defaults. Do not ask the operator to write one in the middle of a task.

## Verify the active installation

Check the source and revision you actually opened. Resolve links and read the
profile, the relevant brand or audience source and the review tools it names.
Confirm one applicable constraint against the current brief. A listed skill or a
public checkout alone cannot establish access to private context. Check again in
each new environment. Record access and missing dependencies privately. Use the
approved brief for any supported work and flag only gaps that affect delivery.

## What the profile contains

A profile uses these headings, in this order. Any may be empty.

- Role and approvals
- Communication
- Page and writing standards
- Numbers and sources
- Offers
- Editing and publishing protocol
- Review before handoff
- Private source map (brand, positioning and data locations)
- Known environment limits
- Recurring mistakes, each with the check that now catches it
- Open questions, with the default in use until the operator rules

## Start your own

Copy [the blank operator profile](../templates/operator-profile.md) and
[the blank brand profile](../templates/brand-profile.md), fill them in, and keep them
outside this repository. The brand profile holds your positioning, voice and visual
identity; the operator profile points to it.

## Precedence

1. The operator's instruction in the current conversation.
2. The project's own rules.
3. The operator profile.
4. Marketing OS doctrine.
5. Examples in Marketing OS.

Nothing below the current instruction may loosen an approval rule: sending, publishing,
spending, or speaking for the operator. When two levels conflict, name the conflict once
and follow the higher level. Never settle a conflict silently.

## What stays private

The profile, the operator's own words, people's names, internal tools and channels,
customer and company data, private term lists, and the record of the operator's edits
stay outside this repository. A lesson from them enters Marketing OS only through
`knowledge-boundaries.md`, rewritten so it holds for any operator.
