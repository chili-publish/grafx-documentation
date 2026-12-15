# Work effectively with the Design Agent

The [Design Agent](/GraFx-Genie/design-agent/) understands plain language, so there is no syntax to learn. These habits get good results. New to the agent? Start with the [tutorial](/GraFx-Genie/design-agent/tutorial/).

## Ask before you instruct

On a template you don't know well, start with a question:

> Explain this template.

> What does the *Toggle badge* action do?

> Why is the *Subhead* frame not visible on the Story layout?

- **Safe**: a question never changes the canvas.
- **Useful**: the answer gives you the names for your next requests.
- **Also for GraFx Studio**: "how do image variables work?" gets an answer from the GraFx documentation, with a link to the page.

## Ask for a plan, then pick from it

> What would you change to turn this into a template end users can use?

You get a proposal: what to make editable, what to lock, where logic is needed. The agent does not act on it. Pick the parts you agree with:

> Do the first three. Leave the price alone, it comes from the data source.

## Name what you mean

> Make the *Headline* frame editable.

- **Names**: a frame name works every time; "the headline" works when only one frame fits. With two candidates, the agent asks which one, with chips.
- **Unclear names**: ask "rename the frames to describe what they contain" first.
- **Selection**: changes apply to the selected layout, and in a multi-page document the selected page, unless you name others ("on all landscape layouts …"). With exactly one frame selected, "this frame" means that frame.

## Give the agent context once

The agent cannot see rules such as "this red is for prices only". Tell it once, in a place that lasts:

- **Variable description**: the purpose of one variable. "Add a description to the *Headline* variable: campaign message, max two lines, shown on all layouts."
- **[Brand Kit description](/GraFx-Genie/design-agent/brand-kit-descriptions/)**: when to use a color, image, style or component.
- **[Custom skill](/GraFx-Genie/design-agent/skills/)**: a way of working that recurs, such as campaign formats, naming or image sources.

When you explain the same thing twice, write it down.

## One intention per message

> Add a 1080 × 1080 px digital layout called *Social square*.

Select the new layout and look at it. Then:

> On *Social square*, move the image to the top half and the copy to the bottom half.

Two turns, two chances to look. One request with four changes works too, but when the result is half right, the wrong part is harder to find and undo. Chain steps when you are sure of the outcome; split them to check each one.

## Check the canvas, and undo freely

- **Look**: the reply says what changed; check it on the canvas before your next request.
- **Try**: switch to Run mode to see what end users will see.
- **Undo**: each change the agent makes is one undo step, however big. ++ctrl+z++ (++cmd+z++ on macOS) reverts it. Then rephrase, rather than asking for a fix on top.

## Stop when it goes the wrong way

The line under your message shows each step as the agent works. When it heads the wrong way, click **Stop**: your request goes back in the text box to adjust and resend. What already landed stays on the canvas until you undo it.

## Mix chat and hands

Drag a frame into place or change a color by hand, then carry on in the chat:

> Align the subhead with the headline's left edge.

The agent reads the template, manual edits included, at the start of every turn. Use the chat for anything structural or repetitive, and your hands for a nudge.

## Ask what changed

> What did you change in this session?

You get a recap for a handover note or a ticket.

## Related

- [How the Design Agent works](/GraFx-Genie/design-agent/how-it-works/): what happens in a turn.
- [What you can ask](/GraFx-Genie/design-agent/commands/): requests by area.
- [Prepare your template](/GraFx-Genie/design-agent/template-setup/): set a template up so the agent does good work.
