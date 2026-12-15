<!--
  GraFx Genie capability page — follows the GraFx Genie hub pattern:
  1. What it is  2. How GraFx Genie helps  3. Where to find it (links out)
  Design Agent has its own sub-section; this page is the concept + entry point.
-->

# Design Agent

## What it is

The **GraFx Genie Design Agent** is a chat inside the GraFx Studio workspace. You describe what you want to create or change in plain language, and the agent operates GraFx Studio for you: it reads the open template, asks when something is unclear, and applies the changes on the canvas while you watch.

Think of it as a design colleague who knows GraFx Studio inside out, works from your Brand Kit, and takes over the repetitive setup work: adding layouts, creating variables, writing Actions, wiring content, animating frames, restructuring a design for a new format. You stay in control. The agent produces the same kind of template you would have built by hand, not a locked or special artifact.

Three things to know before you start:

- **If you can do it in the interface, you can ask for it.** The agent's reach is the GraFx Studio workspace itself: layouts, pages, frames, text, variables, Actions, animation, Brand Kit, media, components, data sources, barcodes. A few settings are out of its reach, such as private data and images from a web address; the agent tells you when you ask for one. See [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).
- **It only does what you ask.** The agent does not tidy up, optimize or add things on its own initiative. Ask for a plan if you want suggestions; ask for a change if you want a change.
- **It works as is, and works better with context.** On any template the agent can explain, change and build. The more it knows about your brand and your way of working, from [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/), [variable descriptions](/GraFx-Studio/guides/template-variables/define/#description) and [custom skills](/GraFx-Genie/design-agent/skills/), the closer its first result is to what you meant.

<iframe width="800" height="450" src="https://www.youtube.com/embed/k4qi3xp2AXs?list=PLMLmEjQJYZnY&controls=1&mute=0&showinfo=0&rel=0&autoplay=0&loop=0" title="Welcome to GraFx Studio Quick Start" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

!!! tip "Watch the quick start series"
    **GraFx Studio Quick Start with Design Agent** is a series of short videos that turns a design into a template, one request at a time.

    [:octicons-link-external-24: Watch the series on YouTube](https://www.youtube.com/playlist?list=PLMLmEjQJYZnY)

## How GraFx Genie helps

Building a Design System in GraFx Studio is largely structural work. The creative already exists (imported from Adobe InDesign, Adobe Photoshop or Figma, or drawn in GraFx Studio itself); what takes time is turning it into something that produces hundreds of on-brand variants: deciding what becomes a variable, adding layouts per channel, anchoring frames so they resize well, adding logic for badges and toggles, connecting a data source.

The Design Agent does that work from a conversation. Big picture, it can:

- **Explain and troubleshoot.** Ask "what does this do?" about a template, an Action or a variable, why a frame is hidden, or how a Studio feature works. "Explain this template" walks through its variables and where each is used, its layouts and its Actions. The agent reads the live document and, when it needs product knowledge, searches the GraFx documentation and links to the page it used.
- **Turn a design into a template.** Make frames editable as variables, lock what must not change, add toggles and conditions through Actions, link image frames to GraFx Media or a connected DAM, set up a data source for batch output.
- **Adapt a design to other formats.** Add layouts by name, canvas preset or custom size, rework the arrangement for a different proportion, make frames pin, stretch, grow or copyfit per layout, add animation to animated layouts.
- **Generate a design from scratch.** Describe a page and the agent designs it with the template's Brand Kit: its text styles, colors, media and logo, on a layout preset or at a size that suits the piece. On a template without a Brand Kit, it first proposes the kit from your environment that fits.
- **Follow your organization's rules.** Brand Kit element descriptions tell the agent when to use which color, image, style or component. Custom skills add your own guidelines and design-system guidance at environment level.
- **Warn you about dependencies.** Before it deletes something, the agent checks what refers to it, so "delete the old badge" warns you about the Action that uses it. A rename updates the Actions that use the old name.

## Three ways to start

How much the agent can do unattended depends on what you give it:

1. **From scratch.** Open any template, or a blank one, and talk. The agent explains, changes and builds from the names and properties it finds in the document. Good for exploring, troubleshooting and quick edits.
2. **From a Brand Kit.** Import a Brand Kit with [descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/) on its colors, media, text styles and components, or ask the agent to apply one of your environment's kits. The agent now designs with your palette and picks the right element for the purpose: generating and adapting designs becomes on-brand by default.
3. **From a Brand Kit and custom skills.** Add [custom skills](/GraFx-Genie/design-agent/skills/) that describe your campaign formats, naming, image sources and rules. A request like "prepare this for the Spring campaign" now produces the same structure every time, the way your team would build it.

Most teams start at 1 to learn what the agent does, and move to 3 for the work they repeat.

## In this section

- [How the Design Agent works](/GraFx-Genie/design-agent/how-it-works/): what happens in a turn, progress, questions, stopping and undo.
- [Tutorial: your first template](/GraFx-Genie/design-agent/tutorial/): turn a sample design into a template end users can fill in, in about 30 minutes.
- [Work effectively](/GraFx-Genie/design-agent/work-effectively/): the habits that get good results.
- [Prepare your template](/GraFx-Genie/design-agent/template-setup/): how the agent reads a template, and how to set one up so the agent does good work, including a blank template for designing from scratch.
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/): writing the descriptions that steer the agent's choice of colors, media, text styles and components.
- [Custom skills](/GraFx-Genie/design-agent/skills/): adding your own instructions in environment settings, with best practices.
- Guides: [adapt an existing design](/GraFx-Genie/design-agent/adapt-a-design/), [design from scratch](/GraFx-Genie/design-agent/design-from-scratch/), [set up batch output](/GraFx-Genie/design-agent/data-source/), [let end users pick images from a folder](/GraFx-Genie/design-agent/image-variables/) and [copy from another template](/GraFx-Genie/design-agent/copy-from-template/).
- [What you can ask](/GraFx-Genie/design-agent/commands/): a reference of the requests the agent understands, by area.
- [Capabilities](/GraFx-Genie/design-agent/capabilities/): which GraFx Studio features the agent supports.
- [Availability and usage](/GraFx-Genie/design-agent/manage/): requirements, the environment-level opt-out, roles, and usage.

## What the Design Agent is not

The name suggests an agent that creates designs, and it can. Its main job, however, is to turn a design into a robust, repeatable template that a Design System can run on. It understands design because placing a QR code or reflowing a landscape layout requires it, not because it replaces the designer.

It also does not publish, approve or distribute anything, it does not alter the assets in your Brand Kit or GraFx Media, and it does not bypass the rules you built into a template. End users in [GraFx Experience](/GraFx-Experience/) never interact with the Design Agent: it lives in the GraFx Studio workspace and is available to users with a Template Designer seat.

### Known limitations

!!! warning "Known limitations"
    - Running the same prompt twice can give different results. Check the outcome on the canvas; the template is fully editable.
    - The agent places images from the Brand Kit or a media connector only, not from a web address. Add the image to GraFx Media or your DAM first.
    - Some GraFx Studio settings are out of the agent's reach, such as private data and a manual image crop. When you ask for one, the agent tells you, and you make that change by hand. See [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).

## Where to find it

The Design Agent is part of **GraFx Studio**, in the template workspace. Availability is controlled per environment, see [Availability and usage](/GraFx-Genie/design-agent/manage/).

- [GraFx Studio](/GraFx-Studio/): the Smart Template editor the agent works in.
- [GraFx Brand Kits](/GraFx-Brand-Kits/): the source of truth the agent designs from.
- [GraFx Genie for Actions](/GraFx-Genie/concepts/actions/): GraFx Genie in the Actions editor, which writes the script of one Action from your description.
- [Use of AI in CHILI GraFx](/CHILI-GraFx/trust/AI/): how AI is governed on the platform.
