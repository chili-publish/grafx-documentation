# Work effectively with the Design Agent

The [Design Agent](/GraFx-Genie/design-agent/) understands plain language, so there is no syntax to learn. What makes the difference is how you work with it: what you ask first, how much you ask at once, and what you write down so you never have to say it twice. These are the habits that get good results, each with requests you can try on any template.

New to the Design Agent? Start with the [tutorial](/GraFx-Genie/design-agent/tutorial/), then come back here.

## Ask before you instruct

On a template you did not build, or one you have not opened in a while, start with a question:

> Explain this template.

> What does the *Toggle badge* action do?

> Why is the *Subhead* frame not visible on the Story layout?

The agent reads the live template and answers in plain language. A question never changes the canvas, and the answer gives you the names you will use in your next requests. It is faster than opening every panel.

When you do not know how a GraFx Studio feature works, ask that too ("how do image variables work?"). The agent answers from the GraFx documentation and links to the page it used.

## Ask for a plan, then pick from it

> What would you change to turn this into a template end users can use?

You get a proposal: which frames should become variables, what should be locked, where logic is needed. The agent does not act on its own proposal. Pick the parts you agree with:

> Do the first three. Leave the price alone, it comes from the data source.

The agent does nothing you did not ask for. Suggestions come when you ask for them; changes come when you ask for them.

## Name what you mean

> Make the *Headline* frame editable.

works every time; "make the headline editable" works when one frame is clearly the headline. When there are two candidates, the agent asks which one, with chips to pick from. Answer with a name, or rename the frames first: "rename the frames to describe what they contain" gives every frame a name you can use.

Select the layout, and in a multi-page document the page, before you ask. Changes apply to the selected layout and page unless you name others ("on all landscape layouts …"). With exactly one frame selected, "this frame" means that frame.

## Give the agent context once

Some things the agent cannot see: that a red is reserved for prices, that the headline has a maximum of two lines, that image variables must point at an approved folder. Tell it once, in the place that lasts:

- A **variable description** for the purpose of one variable: "Add a description to the *Headline* variable: campaign message, max two lines, shown on all layouts."
- A **[Brand Kit description](/GraFx-Genie/design-agent/brand-kit-descriptions/)** for when to use a color, image, style or component.
- A **[custom skill](/GraFx-Genie/design-agent/skills/)** for a way of working that recurs: your campaign formats, naming, image sources.

When you find yourself explaining the same thing twice, that is the cue to write it down.

## One intention per message

> Add a 1080 × 1080 px digital layout called *Social square*.

Select the new layout and look at it. Then:

> On *Social square*, move the image to the top half and the copy to the bottom half.

Two turns, two chances to look. A single "add a social layout and rearrange it and animate it and make everything editable" works too, but when the result is half right, it is harder to see which part went wrong and to undo only that part. Chain steps when you are confident of the outcome; split them when you want to check each one.

## Check the canvas, and undo freely

The reply says what changed; the canvas shows it. Look at the result before your next request, and switch to Run mode to try what end users will see.

Each change the agent makes is one undo step, however big: ++ctrl+z++ (++cmd+z++ on macOS) reverts it. When a result is not what you meant, undo and rephrase rather than asking for a fix on top of it.

## Stop when it goes the wrong way

The line under your message shows each step as the agent works. When you see it heading somewhere you did not mean, click **Stop**. Your request goes back in the text box: adjust it and send it again. What already landed stays on the canvas until you undo it. Stopping is never an error.

## Mix chat and hands

Drag a frame into place, change a color in the properties panel, then carry on in the chat:

> Align the subhead with the headline's left edge.

The agent reads the template at the start of every turn, including your manual edits. There is no mode to switch and no handover. Use the chat for anything structural or repetitive, and your hands for a nudge.

## Ask what changed

> What did you change in this session?

A recap you can paste into a handover note or a ticket.

## Related

- [How the Design Agent works](/GraFx-Genie/design-agent/how-it-works/): what happens in a turn.
- [What you can ask](/GraFx-Genie/design-agent/commands/): requests by area.
- [Prepare your template](/GraFx-Genie/design-agent/template-setup/): set a template up so the agent does good work.
