<!--
  GraFx Genie capability page — follows the GraFx Genie hub pattern:
  1. What it is  2. How GraFx Genie helps  3. Where to find it (links out)
  Design Agent has its own sub-section; this page is the concept + entry point.
-->

# Design Agent

## What it is

The **GraFx Genie Design Agent** is a chat in the GraFx Studio workspace. Describe what you want to create or change, and the agent operates GraFx Studio for you. It reads the open template, asks when something is unclear, and applies the changes on the canvas while you watch.

You stay in control: the result is the same kind of template you would build by hand, fully editable.

Three things to know before you start:

- **If you can do it in the interface, you can ask for it**: layouts, pages, frames, text, variables, Actions, animation, Brand Kit, media, components, data sources and barcodes. See [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).
- **It only does what you ask**: it does not tidy up, optimize or add things on its own. Ask for a plan if you want suggestions.
- **Context makes it better**: it works on any template, and [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/), [variable descriptions](/GraFx-Studio/guides/template-variables/define/#description) and [custom skills](/GraFx-Genie/design-agent/skills/) bring its first result closer to what you meant.

<iframe width="800" height="450" src="https://www.youtube.com/embed/k4qi3xp2AXs?list=PLMLmEjQJYZnY&controls=1&mute=0&showinfo=0&rel=0&autoplay=0&loop=0" title="Welcome to GraFx Studio Quick Start" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

!!! tip "Watch the quick start series"
    **GraFx Studio Quick Start with Design Agent** is a series of short videos that turns a design into a template, one request at a time.

    [:octicons-link-external-24: Watch the series on YouTube](https://www.youtube.com/playlist?list=PLMLmEjQJYZnY)

## How GraFx Genie helps

Building a Design System, a template for hundreds of on-brand variants, is mostly structural work. The Design Agent does that work from a conversation:

- **Explain and troubleshoot**: ask what a template, Action or variable does, why a frame is hidden, or how a feature works. The agent searches the GraFx documentation and links to the page it used.
- **Turn a design into a template**: variables, locked frames, toggles and conditions with Actions, image frames linked to GraFx Media or a digital asset management (DAM) system, a data source for batch output.
- **Adapt a design to other formats**: layouts by name, layout preset or custom size, a new arrangement per proportion, frames that pin, stretch, grow or copyfit, animation.
- **Design from scratch**: describe a page, and the agent designs it with the template's Brand Kit. Without a Brand Kit, it first proposes one from your environment.
- **Follow your rules**: Brand Kit descriptions say when to use which color, image, style or component. Custom skills add your guidelines for the whole environment.
- **Warn you about dependencies**: before a delete, the agent checks whether an Action refers to it, and asks what to do. Before a rename an Action uses, it asks too, then updates the Action for you.

## Three ways to start

The more you give the agent, the more it can do on its own:

| Start | The agent works from | Good for |
|---|---|---|
| **1. From scratch** | Any template, or a blank one: the names and properties in the document | Exploring, troubleshooting, quick edits |
| **2. From a Brand Kit** | A Brand Kit with [descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/) on its colors, media, text styles and components. Import it, or ask the agent to apply one. | Designs and adaptations that are on-brand by default |
| **3. From a Brand Kit and custom skills** | Plus [custom skills](/GraFx-Genie/design-agent/skills/) for your campaign formats, naming, image sources and rules | Repeated work: "prepare this for the Spring campaign" follows your formats and rules, without repeating them in each request |

Most teams start at 1 to learn what the agent does, and move to 3 for the work they repeat.

## In this section

- [How the Design Agent works](/GraFx-Genie/design-agent/how-it-works/): turns, progress, questions, stop and undo.
- [Tutorial: your first template](/GraFx-Genie/design-agent/tutorial/): from sample design to template in about 30 minutes.
- [Work effectively](/GraFx-Genie/design-agent/work-effectively/): habits that get good results.
- [Prepare your template](/GraFx-Genie/design-agent/template-setup/): set up a template the agent reads well, or start from a blank one.
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/): steer which colors, media, text styles and components the agent picks.
- [Custom skills](/GraFx-Genie/design-agent/skills/): your own instructions, per environment.
- Guides: [adapt an existing design](/GraFx-Genie/design-agent/adapt-a-design/), [design from scratch](/GraFx-Genie/design-agent/design-from-scratch/), [set up batch output](/GraFx-Genie/design-agent/data-source/), [let end users pick images from a folder](/GraFx-Genie/design-agent/image-variables/) and [copy from another template](/GraFx-Genie/design-agent/copy-from-template/).
- [What you can ask](/GraFx-Genie/design-agent/commands/): requests by area.
- [Capabilities](/GraFx-Genie/design-agent/capabilities/): which GraFx Studio features the agent supports.
- [Availability and usage](/GraFx-Genie/design-agent/manage/): requirements, opt-out, roles and usage.

## What the Design Agent is not

The Design Agent can create designs, but its main job is to turn a design into a robust, repeatable template. It understands design to do that job well, not to replace the designer.

It does not:

- publish, approve or distribute anything;
- change the assets in your Brand Kit or GraFx Media;
- reach end users: it is for users with a Template Designer seat, and end users in [GraFx Experience](/GraFx-Experience/) never see it.

### Known limitations

!!! warning "Known limitations"
    - The same prompt can give different results. Check the outcome on the canvas; the template is fully editable.
    - The agent places images from the Brand Kit or a media connector only, not from a web address. Add the image to GraFx Media or your DAM first.
    - Some settings are out of the agent's reach, such as private data and a manual image crop. The agent tells you, and you make that change by hand. See [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).

## Where to find it

The Design Agent is part of **GraFx Studio**, in the template workspace. Each environment controls its availability, see [Availability and usage](/GraFx-Genie/design-agent/manage/).

- [GraFx Studio](/GraFx-Studio/): the template editor the agent works in.
- [GraFx Brand Kits](/GraFx-Brand-Kits/): the source of truth the agent designs from.
- [GraFx Genie for Actions](/GraFx-Genie/concepts/actions/): writes the script of one Action from your description, in the Actions editor.
- [Use of AI in CHILI GraFx](/CHILI-GraFx/trust/AI/): how AI is governed on the platform.
