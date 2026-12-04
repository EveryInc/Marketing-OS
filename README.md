# MarketingOS

**Marketing skills for AI agents that keep the lessons from your edits.** MarketingOS
helps an agent plan a strategy, take it to market, write the copy and direct the visuals.
When you correct its work, it saves the lesson to your profile and uses it on the next
piece. When a fact is missing, it says so instead of making one up.

## Before and after

You give it your notes on what your product did and ask for one line about it.

**A typical agent writes:**

> The agent can update a website.

**MarketingOS writes it as proof a reader can picture:**

> **Request:** Replace the speaker's image on the website.
> **Action:** Find the approved asset in Figma and update the page.
> **Result:** Open a pull request with the change.

## Try it in two minutes

Install it first (see Install below), then paste this into Claude Code:

```text
Use the Compound Strategy skill. Here is my product in one paragraph: [paste it].
Write the positioning in one sentence, then three launch headlines.
For each headline, say what proof a reader would need to believe it.
```

Then rewrite one headline the way you like it and ask for three more. The new ones
follow your edit.

## Four workflows

| Workflow | Use it to | Start |
|---|---|---|
| Compound Strategy | Decide what to do, for whom, and why | [Open](workflows/compound-strategy/SKILL.md) |
| Compound GTM (go-to-market) | Turn an approved strategy into a launch or campaign plan | [Open](workflows/compound-gtm/SKILL.md) |
| Compound Copywriting | Write and revise the words | [Open](workflows/compound-copywriting/SKILL.md) |
| Compound Art Direction | Direct and make the visuals | [Open](workflows/compound-art-direction/SKILL.md) |

Ask for the outcome you want, and Claude picks the workflow. You can also call one by
name.

## Install

In Claude Code, add this repository as a plugin source, then install the plugin:

```text
/plugin marketplace add EveryInc/Marketing-OS
/plugin install marketing-os@every-marketing-os
```

Claude Code then lists four skills, one for each workflow. To update later, run
`/plugin marketplace update every-marketing-os`.

Another way to install, for any agent host that reads a skills folder: copy the whole
repository in as one folder. Claude Code then lists one skill, every-marketing-os, which
picks the workflow for you. A host that searches subfolders also lists the four
workflows. Pick one way to install; doing both lists the workflows twice.

```sh
git clone https://github.com/EveryInc/Marketing-OS.git ~/.claude/skills/every-marketing-os
```

Keep the folder whole. The four workflows load shared files from elsewhere in it.

## Use your own brand

MarketingOS ships with no brand of its own. Fill in two blank files and keep them
outside this folder:

- [Operator profile](foundation/marketing-os/templates/operator-profile.md): how you
  want the agent to work, write and ask for approval. Lessons from your edits are saved
  here, so set it up before you expect them to carry over.
- [Brand profile](foundation/marketing-os/templates/brand-profile.md): your positioning,
  voice and visual identity.

If you keep them inside this folder, put them only in `.private/`, which git and the
release package ignore. [Operator context](foundation/marketing-os/references/operator-context.md)
explains where MarketingOS looks for them.

## More

- How it is built, how to check a release, and what is finished:
  [ARCHITECTURE.md](ARCHITECTURE.md)
- What changed: [CHANGELOG.md](CHANGELOG.md)

The repository currently has no declared license. Confirm licensing with the repository
owner before redistribution through a skill library.

Made by [Every](https://every.to).
