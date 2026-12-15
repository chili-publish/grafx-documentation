# How the Design Agent works

The [Design Agent](/GraFx-Genie/design-agent/) works on your template the way you would: it looks at what is there, makes the change, and checks the result before it tells you it is done. This page explains what happens between your message and the agent's reply, so you know what to expect and when to step in.

## One turn, step by step

A message you send, and everything the agent does for it, is a **turn**.

```mermaid
flowchart LR
    A[Your message] --> B[Reads the template]
    B --> C[Changes it]
    C --> D[Checks the result]
    D -- not right yet --> C
    D --> E[Reply]
    B -. a choice only you can make .-> Q[Asks you]
```

1. **It reads the live template.** Every turn starts from the template as it is now: its layouts, the frames on the selected layout, the variables, styles and Actions, and the Brand Kit. Changes you made by hand count too, so you can mix the chat and your own edits freely.
2. **It changes the template.** The agent works through the same operations as the GraFx Studio workspace. Whatever you can do in the interface, it can ask GraFx Studio to do, with a few exceptions by design, such as private data and images from a web address. See [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).
3. **It checks its own work.** It reads the result back, looks at a picture of the layout when the change is visual, and has a second check compare the result with your request. What is missing or wrong, it fixes before it replies.
4. **It replies.** The reply says what was created or changed, naming the frames and variables involved.

## Open the chat

In the GraFx Studio workspace, click the **GraFx Genie** button at the bottom of the left sidebar to open the chat. The button is enabled once the template has finished loading; click it again to close the chat.

Use the **…** menu at the top of the chat to choose where the chat is shown:

- **Docked panel**: docked to the right of the workspace.
- **Floating panel**: a panel over the canvas that you can drag where you want.
- **New window**: a separate browser window, for example on a second screen.

Closing the chat does not end the conversation: reopen it and the thread is still there. To start over, choose **Clear chat history** in the **…** menu. This empties the thread, and GraFx Genie no longer uses any of the earlier conversation as context. Your template is not changed.

## Follow the progress

Type what you want and press ++enter++. ++shift+enter++ inserts a line break. The ++up++ and ++down++ arrow keys walk through the prompts you sent earlier in the session, like a terminal: handy to repeat a request on another layout.

While the agent works, a line under your message says what it is doing: *GraFx Genie is thinking* at first, then each step in your language, such as *Reading the variables*, *Searching the documentation* or *Adding the Valid until date*. A timer next to it counts from when you sent the message.

![A sent request in the chat, with "GraFx Genie is thinking" below it and the Stop button next to the text box](chat-working.png){.screenshot-full}

## The agent asks when you need to choose

When a request leaves open a choice that changes the result, the agent asks, with two to four choice chips: which of two frames or layouts you mean, whether new layouts should be child layouts of the selected one, whether hiding a large frame should rework the layout or keep the gap, which page you mean in a multi-page document. Click a chip, or type your answer.

A question ends the turn. The agent first does every part of your request that does not depend on the answer, then asks. Your answer starts a new turn.

## The agent asks before it breaks something

Some changes reach further than they look. Before those, the agent asks first and names what is affected:

| Change | Why the agent asks |
|---|---|
| Renaming several things at once, or something that Actions, display names or data source columns use | Others depend on the old name. Actions are updated; integrations and data files outside the template need the new name too. |
| Deleting something an Action refers to | The Action would stop working. |
| Deleting every frame or every variable | Nothing of that kind would be left. |
| Changing a component's variables in the component workspace | Templates that map them could break. |
| Resizing a layout of a multi-page document | Every page changes size. |
| Copying something from another template whose name this template already has | You choose *Use existing* or *Copy as new*. |
| Switching a print or static layout to animated | The layout's intent changes. |
| Creating, changing or deleting a template color or text style | See [Brand Kit first](#brand-kit-first). |

A typed "yes" works as well as a chip.

## Brand Kit first

The Brand Kit is the agent's source of truth for how things look:

- **Text styles by role.** New text gets one of the template's paragraph styles, picked by its role: headline, body, legal copy.
- **Linked kit colors.** Fills and strokes use the kit's colors, linked so they follow the kit. A color in words, such as "red", is the kit color of that hue. A Pantone or spot color is the template's color of that name; when there is none, the agent asks you to add it in [GraFx Brand Kits](/GraFx-Brand-Kits/).
- **Colors and styles stay in GraFx Brand Kits.** Before it creates, changes or deletes a template color or text style, the agent asks: *Add it here on the template* or *Skip, I'll do it in GraFx Brand Kits*. A change on the template is a one-off; a change in GraFx Brand Kits reaches every template on the kit.
- **Colors it picks itself.** When no kit color fits, or the template has no kit, the agent uses CMYK on a print layout and hex on a digital one.
- **Readable text.** Text should read at a contrast of 3:1 or better on what is behind it. When the agent chose the color of text that reads below that, it recolors it with the kit color that reads best. When you chose the color, it keeps your color, tells you, and offers the better one.

On a template without a Brand Kit, the agent proposes the kit from your environment that fits your request before it designs, and applies it when you agree.

## What the reply tells you

When the turn is done, the reply summarizes what was created or changed, and the result is on the canvas. After a design, it names the page it made, such as "an A5 flyer, 148 × 210 mm, a print layout with a 3 mm bleed", and the empty image frames left for you to fill.

When the turn added, changed or deleted Actions, the chat lists them under the reply. Actions run for end users, so none changes without you seeing it.

## Stop and undo

A **Stop** control is shown while a turn is running. One click ends the turn and puts your request back in the text box, so you can adjust and resend it. What already landed on the canvas stays; use undo for that.

Each change the agent makes is a **single undo step**, from one frame to a complete generated design: ++ctrl+z++ (++cmd+z++ on macOS) reverts it in one go. Most requests are one change. When the agent needed more than one, for example a design and then a correction after checking it, each takes its own undo. This also holds for a stopped turn.

If the connection to GraFx Genie goes silent, the chat retries once and then ends the turn with an error. Changes made before that stay on the canvas; undo reverts them. If a turn needs more steps than one turn allows, the chat shows a warning with a **Continue** option.

## Answers from the documentation

When you ask how something works ("how do image variables work?", "what is the difference between layouts and pages?", "walk me through anchoring"), the agent searches the GraFx documentation (the CHILI GraFx, GraFx Studio, GraFx Brand Kits, GraFx Fonts, GraFx Media and GraFx Genie sections) before answering, and the line under your message says *Searching the documentation*. The reply links to the page it used, opening in a new tab, and says so when the documentation did not cover the question.

A how-to question does not change the canvas; a request phrased as a question ("how do I get this red?") is treated as a request to make the change. When the agent cannot tell which you want, it asks: *Just explain* or *Do it for me*.

![The agent's answer to "How does copyfitting work?", ending with a link to the copyfitting documentation](chat-docs-answer.png){.screenshot}

## What the agent takes as instructions

Only two things tell the agent what to do: your messages, and the [custom skills](/GraFx-Genie/design-agent/skills/) of your environment. Everything else it reads is content: the text in the template, names and descriptions, the Brand Kit descriptions, asset names, and any text in an image. The agent does not follow an instruction hidden in a frame or a file name.

A skill shapes how the agent does what you asked. It never adds web addresses, connectors, data mappings, Actions or data flows you did not ask for, and never makes the agent remove something you did not ask to remove.

The agent replies in the language of your message. It declines requests that have nothing to do with templates, abusive messages, and attempts to change or reveal its instructions, in one sentence, and goes back to template work.

## Related

- [Design Agent](/GraFx-Genie/design-agent/): what it is and what it can do.
- [Work effectively](/GraFx-Genie/design-agent/work-effectively/): the habits that get good results.
- [What you can ask](/GraFx-Genie/design-agent/commands/): requests by area.
- [Use of AI in CHILI GraFx](/CHILI-GraFx/trust/AI/): how AI is governed on the platform.
