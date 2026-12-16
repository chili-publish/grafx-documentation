# How the Design Agent works

The [Design Agent](/GraFx-Genie/design-agent/) works on your template the way you would.

## One turn, step by step

A **turn** is one message you send and everything the agent does for it.

```mermaid
flowchart LR
    A[Your message] --> B[Reads the template]
    B --> C[Changes it]
    C --> D[Checks the result]
    D -- not right yet --> C
    D --> E[Reply]
    B -. a choice only you can make .-> Q[Asks you]
```

1. **It reads the live template**: layouts, the frames on the selected layout, variables, styles, Actions and the Brand Kit. Your own edits count too, so you can mix the chat and hand edits freely.
2. **It changes the template**: using the same operations as the GraFx Studio workspace, with a few [exceptions](/GraFx-Genie/design-agent/capabilities/).
3. **It checks its own work** as it goes: text that fits its frame, text that reads on its background, and room between elements and to the edges. It reads the result back, looks at the layout after a visual change, and checks it against your request. It fixes what is missing or wrong.
4. **It replies**: see [What the reply tells you](#what-the-reply-tells-you).

## Open the chat

Click the **GraFx Genie** button at the bottom of the left sidebar of the workspace. The button becomes available once the template has loaded; click it again to close the chat.

In the **…** menu at the top of the chat, choose where the chat is shown:

- **Docked panel**: to the right of the workspace.
- **Floating panel**: over the canvas, where you drag it.
- **New window**: a separate browser window, for example on a second screen.

Closing the chat keeps the conversation. To start over, choose **Clear chat history** in the **…** menu: the agent empties the thread and no longer uses it as context. Your template does not change.

## Follow the progress

- **Send**: press ++enter++. ++shift+enter++ inserts a line break.
- **Repeat a prompt**: ++up++ and ++down++ bring back the prompts you sent earlier in the session.
- **Watch the steps**: a line under your message shows what the agent is doing, such as *GraFx Genie is thinking*, *Reading the variables* or *Searching the documentation*. A timer counts from when you sent the message.

![A sent request in the chat, with the live line showing the current step and a timer, and the Stop button next to the text box](chat-working.png){.screenshot-full}

## The agent asks when you need to choose

When a choice changes the result, the agent asks with two to four choice chips. Click a chip or type your answer. For example:

- which frame or layout you mean, or which page in a multi-page document;
- whether new layouts become child layouts of the selected one;
- whether hiding a large frame reworks the layout or keeps the gap.

A question ends the turn, after the agent has done every part that does not depend on the answer. Your answer starts a new turn.

## The agent asks before it breaks something

Before a change that reaches further than it looks, the agent asks and names what is affected. A typed "yes" works as well as a chip.

| Change | Why the agent asks |
|---|---|
| Renaming several things at once, or a name that Actions, display names or data source columns use | The agent updates Actions; integrations and data files outside the template need the new name too. |
| Deleting something an Action refers to | The Action would stop working. |
| Deleting every frame or every variable | Nothing of that kind would be left. |
| In a component: removing a variable, changing its type, making it required, switching *Available for mapping* off, or narrowing its limits | Templates that map the variable could break. |
| Resizing a layout of a multi-page document | Every page changes size. |
| Copying something from another template whose name this template already has | You choose *Use existing* or *Copy as new*. |
| Animating a print or static layout | Only animated layouts animate, so the layout would switch to animated. |
| Creating, changing or deleting a template color or text style | See [Brand Kit first](#brand-kit-first). |

![The agent proposes new frame names and asks before renaming them, with the Rename and Cancel choice chips](chat-question.png){.screenshot}

## Brand Kit first

The Brand Kit is the agent's source of truth for how things look:

- **Text styles by role**: new text gets the paragraph style for its role, such as headline, body or legal copy.
- **Linked kit colors**: fills and strokes use kit colors, linked so they follow the kit. "Red" means the kit color of that hue. A Pantone or spot color is the template's color of that name; if there is none, the agent asks you to add it.
- **Its own colors**: when no kit color fits, or there is no kit, CMYK on a print layout and hex on a digital one.
- **Readable text**: at least 3:1 contrast against the background. Text the agent colored gets the kit color that reads best. Text you colored keeps your color, and the agent offers the better one.

Colors and text styles belong in GraFx Brand Kits. Before it creates, changes or deletes one on the template, the agent asks you to choose:

- *Add it here on the template*, or *Change it here…* or *Delete it here…*: the agent makes a one-off change on this template.
- *Skip, I'll do it in GraFx Brand Kits*: nothing changes here. A change in [GraFx Brand Kits](/GraFx-Brand-Kits/) reaches the templates on the kit at their next [sync](/GraFx-Studio/guides/brandkits/#keep-a-brand-kit-in-sync). A sync does not remove an element you deleted in the kit.

![The agent asks where to add a new color, with the choices Add it here on the template and Skip, I'll do it in GraFx Brand Kits](chat-brand-kit-question.png){.screenshot}

Before it designs on a template without a Brand Kit, the agent proposes a kit from your environment, and applies it when you agree.

## What the reply tells you

- **What changed**: what was created or changed, naming the frames and variables. The result is on the canvas.
- **After a design**: the page it made, such as "an A5 flyer, 148 × 210 mm, a print layout with a 3 mm bleed", and the empty image frames for you to fill.
- **Actions**: a list of the Actions the turn added, changed or deleted. Actions run for end users, so none changes without you seeing it.

![The agent's reply after adding a toggle for the name tag, with the Action it added listed under the reply](chat-reply.png){.screenshot}

## Stop and undo

- **Stop**: shown while a turn runs. It ends the turn and puts your request back in the text box. What already landed on the canvas stays.
- **Undo**: each change the agent makes is a **single undo step**, from one frame to a complete design: ++ctrl+z++ (++cmd+z++ on macOS). A turn with more than one change, such as a design and a fix, takes one undo per change, also when you stopped it.
- **Failed step**: a step that fails rolls itself back, so the template is never left half-changed. The agent then tries another way.
- **Lost connection**: the chat retries, then ends the turn with an error. Undo reverts what landed before that.
- **Continue**: when a turn needs more steps than one turn allows, a warning offers a **Continue** option.

## Answers from the documentation

Ask how something works, such as "how do image variables work?". The agent searches the CHILI GraFx, GraFx Studio, GraFx Brand Kits, GraFx Fonts, GraFx Media and GraFx Genie sections of the documentation.

The reply links to the page it used, in a new tab. When the documentation does not cover the question, the reply says so.

A how-to question does not change the canvas. A request phrased as a question, such as "how do I get this red?", makes the change. When the agent cannot tell, it asks: *Just explain* or *Do it for me*.

![The agent's answer to "How does copyfitting work?", ending with a link to the text frame Auto Resize guide](chat-docs-answer.png){.screenshot}

## What the agent takes as instructions

Only your messages and your environment's [custom skills](/GraFx-Genie/design-agent/skills/) tell the agent what to do. Everything else is content, and the agent does not follow instructions in it: template text, names, descriptions, asset and file names, text in an image.

The agent replies in the language of your message. It declines off-topic requests, abusive messages and attempts to change or reveal its instructions in one sentence, and goes back to template work.

## Related

- [Design Agent](/GraFx-Genie/design-agent/): what it is and what it can do.
- [Work effectively](/GraFx-Genie/design-agent/work-effectively/): the habits that get good results.
- [What you can ask](/GraFx-Genie/design-agent/commands/): requests by area.
- [Use of AI in CHILI GraFx](/CHILI-GraFx/trust/AI/): how AI is governed on the platform.
