# Tutorial: your first template with the Design Agent

In this tutorial you turn a finished design into a template that end users can fill in, using only the chat of the [Design Agent](/GraFx-Genie/design-agent/). You start from a sample: a static A4 promotion for a weekend brunch. By the end, end users can change the headline, the price and the photo, switch a discount badge on and off, and produce the same promotion as a social media post.

It takes about 30 minutes. You need a Template Designer seat in an environment where the Design Agent is available, see [Availability and usage](/GraFx-Genie/design-agent/manage/).

!!! note "Your results can differ"
    The agent writes its own replies and picks its own names, so your chat will not match this page word for word. When a result is not what you expected, undo it with ++ctrl+z++ (++cmd+z++ on macOS) and ask again.

## 1. Import the sample and open the chat

1. Download the sample template: [design-agent-tutorial.zip](design-agent-tutorial.zip).
2. In GraFx Studio, go to **Templates › Import .ZIP** and select the file.
3. Open the imported template. It has one A4 portrait print layout with a 3 mm bleed: a photo, a headline, body copy, a price, a round discount badge, a logo and a legal line. Its frames still have their default names, such as *Text 1* and *Image 1*, and it has no variables or Actions yet.
4. Click the **GraFx Genie** button at the bottom of the left sidebar to open the chat.

## 2. Let the agent explain the template

Start with a question:

> Explain this template.

The agent reads the template and describes it: one layout, the frames and what they hold, and that there are no variables or Actions yet. A question never changes the canvas, so this is always a safe first message on a template you don't know.

## 3. Give the frames names

Names like *Text 3* make every later request harder. Ask the agent to fix them:

> Rename the frames to describe what they contain.

Renaming several things at once is one of the changes the agent [asks about first](/GraFx-Genie/design-agent/how-it-works/#the-agent-asks-before-it-breaks-something). It lists the names it proposes, such as *Headline*, *Price* and *Lifestyle photo*, and asks you to confirm. Click the chip that confirms, or type "yes". To use names of your own, type them instead: "call the round shape *Badge*".

Check the Layers panel: every frame now has a name you can use in the chat.

## 4. Make the content editable

> Make the headline, the price and the lifestyle photo editable.

The agent creates three variables and links each to its frame:

- two text variables that hold the current headline and price, so the design looks the same, and the text keeps its style;
- an image variable on your environment's default media connector, such as GraFx Media, so end users can pick another photo.

Open the Variables panel to see them. The reply names each variable and the frame it fills.

## 5. Add a toggle for the badge

> Add a toggle so end users can show or hide the discount badge.

A toggle is two things: a boolean variable, such as *Show badge*, and an Action that shows or hides the badge frames when it changes. The agent makes both. Under its reply, the chat lists the new Action: every Action the agent adds, changes or deletes is listed there, because Actions run for end users.

Open the Actions panel to read the Action. It is a regular Action, like one you would write by hand.

## 6. Add a social media layout

> Add a 1080 × 1080 px social layout called *Social square*.

The agent adds the layout as a child of the A4 layout, so it inherits the frames, and sets it to 1080 × 1080 px. A square is shorter than A4, so the inherited design rarely fits as it is. The agent looks at the new layout and, when something is cut off or overlaps, says so and offers to rework it. Accept the offer, or ask:

> Rework the design of *Social square* so everything fits.

A rework keeps your photo, variables and copy. Frames the square design does not use, such as the legal line, are hidden on that layout, not deleted. Select *Social square* in the Layouts panel to look at the result.

## 7. Make the layout responsive

End users will not resize this layout, but the frames should still hold together when the size changes, for example when you add a 1080 × 1350 px layout later. Select *Social square*, then:

> Make this layout responsive.

Watch the line under your message: the agent anchors each frame by its role (the photo stretches, the logo stays in its corner, the headline shrinks long text to fit), then tries the layout at three other sizes on temporary layouts, fixes what does not hold, and removes them again. The layout itself keeps its size.

## 8. Undo a change

Press ++ctrl+z++ (++cmd+z++ on macOS) once. The anchoring from step 7 is undone in one go: each change the agent makes is one undo step. Redo it, or ask again.

Undo is your safety net for everything the agent does. When a result is not what you meant, undo it and rephrase, rather than asking for a fix on top.

## 9. Try it as an end user

Switch to **Run** mode and use the template the way end users will:

1. Change the headline and the price in the form.
2. Pick another photo.
3. Switch the badge off and on.
4. Switch between the A4 and *Social square* layouts.

Everything you built in the chat is a regular part of the template: variables, an Action, a layout and anchors. Edit any of it by hand, or keep going in the chat.

## What you learned

- Ask first: "explain this template" is a safe start on any template.
- Name things, so every later request is clear.
- The agent asks before changes that reach further than they look, such as renaming several frames.
- Changed Actions are listed under the reply.
- Each change is one undo step.

## Next steps

- [Work effectively](/GraFx-Genie/design-agent/work-effectively/): the habits that get good results on your own templates.
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/) and [custom skills](/GraFx-Genie/design-agent/skills/): give the agent your brand and your way of working, once.
- [Guide: adapt an existing design](/GraFx-Genie/design-agent/adapt-a-design/): the same steps on your own design, with more layouts, animation and a DAM.
