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

- **If you can do it in the interface, you can ask for it.** The agent's reach is the GraFx Studio workspace itself: layouts, pages, frames, text, variables, Actions, animation, Brand Kit, media, components, data sources, barcodes. A few settings are out of its reach, such as private data and images from a web address; the agent tells you when you ask for one. See [what the Design Agent supports](/GraFx-Genie/design-agent/beta-status/).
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

- [How a conversation works](#how-a-conversation-works) (below): turns, progress, questions, stopping and undo.
- [Tutorial: work effectively with the Design Agent](/GraFx-Genie/design-agent/tutorial/): a first session, and the habits that get good results.
- [Prepare your template](/GraFx-Genie/design-agent/template-setup/): how the agent reads a template, and how to set one up so the agent does good work, including a blank template for designing from scratch.
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/): writing the descriptions that steer the agent's choice of colors, media, text styles and components.
- [Custom skills](/GraFx-Genie/design-agent/skills/): adding your own instructions in environment settings, with best practices.
- [What you can ask](/GraFx-Genie/design-agent/commands/): a reference of the commands and questions the agent understands, by area.
- [Guide: adapt an existing design](/GraFx-Genie/design-agent/adapt-a-design/) and [Guide: design from scratch](/GraFx-Genie/design-agent/design-from-scratch/): two worked examples.
- [Availability and usage](/GraFx-Genie/design-agent/manage/): the environment-level opt-out, roles, and usage.

## How a conversation works

### Open the chat

In the GraFx Studio workspace, click the **GraFx Genie** button at the bottom of the left sidebar to open the chat. The button is enabled once the template has finished loading; click it again to close the chat.

Use the **…** menu at the top of the chat to choose where the chat is shown:

- **Docked panel**: docked to the right of the workspace.
- **Floating panel**: a panel over the canvas that you can drag where you want.
- **New window**: a separate browser window, for example on a second screen.

Closing the chat does not end the conversation: reopen it and the thread is still there. To start over, choose **Clear chat history** in the **…** menu. This empties the thread, and GraFx Genie no longer uses any of the earlier conversation as context. Your template is not changed.

### Send a message

Type what you want and press ++enter++. ++shift+enter++ inserts a line break. While the agent is working, the send button makes way for a **Stop** button, and a line under your message says what the agent is doing: *GraFx Genie is thinking* at first, then each step, such as *Searching the documentation* or *Adding the Valid until date*. A timer next to it counts from when you sent the message.

![A sent request in the chat, with "GraFx Genie is thinking" below it and the Stop button next to the text box](chat-working.png){.screenshot-full}

A message you send is a **turn**. A turn can involve several steps: the agent reads the template, makes the change, checks the result against your request, and corrects what is missing or wrong before it replies. For a design or a moved frame, it also looks at a picture of the layout. The line under your message follows each step.

The ++up++ and ++down++ arrow keys walk through the prompts you sent earlier in the session, like a terminal: handy to repeat a command on another layout.

### The agent asks before guessing

When a request leaves open a choice that changes the result, the agent asks, often with choice chips you can click: which of two frames or layouts you mean, whether new layouts should be child layouts of the selected one, whether hiding a large frame should rework the layout or keep the gap, which page you mean in a multi-page document. Click a chip or type your answer.

A question ends the turn. The agent first does every part of your request that does not depend on the answer, and your answer starts a new turn.

![The agent asking "should the lifestyle image be a static asset or variable-driven?", with two chips: Static image and Variable image](chat-question.png){.screenshot-full}

When the turn is done, the reply summarizes what was created or changed, naming the frames and variables involved, and the result is on the canvas. When the turn added, changed or deleted Actions, the chat lists them under the reply: Actions run for end users, so none changes without you seeing it.

![The reply after choosing Variable image: the agent created the Lifestyle image variable, bound it to the Lifestyle photo frame, and the two new frames show on the A4 page](chat-reply.png){.screenshot}

Before a change that can break something, the agent asks first and names what is affected:

- renaming something that Actions, display names or data source columns use;
- deleting something an Action refers to, or every frame or variable of the template;
- resizing a layout of a multi-page document, which resizes every page;
- creating, changing or deleting a template color or text style. [GraFx Brand Kits](/GraFx-Brand-Kits/) manages those for every template on the kit, so the agent offers to make a one-off change here, or to leave it for you to do in GraFx Brand Kits.

### Stop and undo

A **Stop** control is shown while a turn is running. One click ends the turn and puts your request back in the text box, so you can adjust and resend it. What already landed on the canvas stays; use undo for that.

Each change the agent makes is a **single undo step**, from one frame to a complete generated design: ++ctrl+z++ (++cmd+z++ on macOS) reverts it in one go.

Most requests are one change. When the agent needed more than one, for example a design and then a correction after checking it, each takes its own undo. This also holds for a stopped turn.

If the connection to GraFx Genie goes silent, the chat retries once and then ends the turn with an error. Changes made before that stay on the canvas; undo reverts them. If a turn needs more steps than one turn allows, the chat shows a warning with a **Continue** option.

### Answers grounded in the documentation

When you ask how something works ("how do image variables work?", "what is the difference between layouts and pages?", "walk me through anchoring"), the agent searches the GraFx documentation (the CHILI GraFx, GraFx Studio, GraFx Brand Kits, GraFx Fonts, GraFx Media and GraFx Genie sections) before answering, and the line under your message says *Searching the documentation*. The reply links to the page it used, opening in a new tab, and says so when the documentation did not cover the question. A how-to question does not change the canvas; a request phrased as a question ("how do I get this red?") is treated as a request to make the change. When the agent cannot tell which you want, it asks: *Just explain* or *Do it for me*.

![The agent's answer to "How does copyfitting work?", ending with a link to the copyfitting documentation](chat-docs-answer.png){.screenshot}

## What the Design Agent is not

The name suggests an agent that creates designs, and it can. Its main job, however, is to turn a design into a robust, repeatable template that a Design System can run on. It understands design because placing a QR code or reflowing a landscape layout requires it, not because it replaces the designer.

It also does not publish, approve or distribute anything, it does not alter the assets in your Brand Kit or GraFx Media, and it does not bypass the rules you built into a template. End users in [GraFx Experience](/GraFx-Experience/) never interact with the Design Agent: it lives in the GraFx Studio workspace and is available to users with a Template Designer seat.

### Known limitations

!!! warning "Known limitations"
    - Running the same prompt twice can give different results. Check the outcome on the canvas; the template is fully editable.
    - The agent places images from the Brand Kit or a media connector only, not from a web address. Add the image to GraFx Media or your DAM first.
    - Some GraFx Studio settings are out of the agent's reach, such as private data and a manual image crop. When you ask for one, the agent tells you, and you make that change by hand. See [what the Design Agent supports](/GraFx-Genie/design-agent/beta-status/).

## Where to find it

The Design Agent is part of **GraFx Studio**, in the template workspace. Availability is controlled per environment, see [Availability and usage](/GraFx-Genie/design-agent/manage/).

- [GraFx Studio](/GraFx-Studio/): the Smart Template editor the agent works in.
- [GraFx Brand Kits](/GraFx-Brand-Kits/): the source of truth the agent designs from.
- [GraFx Genie for Actions](/GraFx-Genie/concepts/actions/): GraFx Genie in the Actions editor, which writes the script of one Action from your description.
- [Use of AI in CHILI GraFx](/CHILI-GraFx/trust/AI/): how AI is governed on the platform.
