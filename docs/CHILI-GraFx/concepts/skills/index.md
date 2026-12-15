# Skills

A **skill** is a reusable, plain-language instruction that tells GraFx Genie *how* to do a kind of task in your environment. A Brand Kit says what your brand looks like; a skill says how your organization works.

The [GraFx Genie Design Agent](/GraFx-Genie/design-agent/) uses skills in GraFx Studio.

## Why skills

Without skills, you explain your formats, digital asset management (DAM) folders and naming in every chat, and results differ between designers. A skill captures that knowledge once, for the whole environment.

Typical skills:

- **Layout sets**: the layouts a campaign needs, and how each is arranged.
- **Images**: approved DAM folders, subject types, lifestyle image or packshot.
- **Variables**: naming, grouping, defaults and descriptions.
- **Connectors**: how a custom media or data connector is organized, such as its folders or price column.
- **Tone of voice**: how placeholder and default copy sounds.
- **Vocabulary**: your own terms, such as a retailer's in-store zones and what each means for the design.
- **Hard rules**: legal copy on print layouts, logo clear space, elements that are never variable.

Use a skill for rules and procedures that recur. A one-off instruction belongs in the chat. A fact about one Brand Kit element belongs in its [description](/GraFx-Brand-Kits/concepts/elements/#descriptions).

## How skills work

- **Per environment**: admins manage skills in **Environment settings › Skills**, up to 10 per environment.
- **Three parts**: a name, a description that says when the skill applies, and Markdown instructions that say what to do.
- **Applied when they fit**: with every message, GraFx Genie follows the enabled skills whose description fits the request.
- **Written or generated**: write a skill yourself, or let GraFx Genie generate it from a short brief, grounded in what the agent can do and in the GraFx documentation.
- **Portable**: export and import skills as JSON files to move them from a Sandbox environment to production.

## Where to go next

- [Manage skills](/CHILI-GraFx/guides/manage-skills/): create, edit, enable, import, export and delete skills.
- [Custom skills for the Design Agent](/GraFx-Genie/design-agent/skills/): how the agent uses skills, best practices and examples.
- [Environments](/CHILI-GraFx/concepts/environments/): where environment settings live.
