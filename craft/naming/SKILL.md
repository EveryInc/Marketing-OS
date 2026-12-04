# Naming

Naming for sub-brands, features, products, and rituals across a brand portfolio. This
skill handles both generation (creating candidate names) and evaluation (scoring them
against criteria). It draws on archetyping for audience resonance and brand-voice for
tonal fit.

Names are one of the highest-leverage brand decisions — hard to change, easy to get wrong.
This skill is designed to make the process rigorous rather than subjective.

## System

Naming is composed of three reference files:

### references/principles.md
The principles that govern good names — distinctiveness, memorability, ownability, and
meaning. The criteria a name must meet before it advances.

### references/methodology.md
How we generate candidates and how we evaluate them. The process from brief through
longlist through shortlist through final recommendation.

### references/trademark-considerations.md
Practical trademark guidance — what to check, when to check it, and how trademark
risk factors into the evaluation process. Not legal advice; directional input for the
naming process.

## When to invoke

- When a new product, feature, or sub-brand needs a name
- When renaming an existing brand or product
- When evaluating a shortlist of name candidates against brand criteria
- When the task involves naming architecture (how names relate across the portfolio)
- When generating names for rituals, programs, or internal initiatives

## Reference routing

| Task type | Load |
|---|---|
| Evaluating name quality or setting criteria | `references/principles.md` |
| Running a naming process end-to-end | `references/methodology.md` |
| Checking trademark viability or risk | `references/trademark-considerations.md` |
| Aligning with the brand's own naming patterns | The brand's naming conventions, kept with its brand-voice or positioning files |

## Dependencies

- `foundation/marketing-os`
- `marketing-science/archetyping`
- `brand-voice/{relevant brand}` (loaded dynamically)

## Status

Reference skeletons are in place. Principles and methodology will be populated first.
Each brand keeps its own naming conventions outside this skill.
