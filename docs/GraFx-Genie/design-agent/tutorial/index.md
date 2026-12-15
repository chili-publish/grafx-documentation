# Tutorial: your first template with the Design Agent

Turn a static A4 promotion for a weekend brunch into a template, using only the chat of the [Design Agent](/GraFx-Genie/design-agent/). End users can then:

- change the headline, the price and the photo;
- switch a discount badge on and off;
- produce the same promotion as a social media post.

It takes about 30 minutes. You need a Template Designer seat in an environment with the Design Agent, see [Availability and usage](/GraFx-Genie/design-agent/manage/).

!!! note "Your results can differ"
    The agent writes its own replies and picks its own names, so your chat will not match this page word for word. When a result is not what you expected, undo it with ++ctrl+z++ (++cmd+z++ on macOS) and ask again.

## 1. Import the sample and open the chat

1. Download the sample template: [design-agent-tutorial.zip](design-agent-tutorial.zip).
2. In GraFx Studio, go to **Templates › Import .ZIP** and select the file.
3. Open the imported template.
4. Click the **GraFx Genie** button at the bottom of the left sidebar to open the chat.

The sample is one A4 portrait print layout with a 3 mm bleed: a photo, headline, body copy, price, round discount badge, logo and legal line. The frames have default names, such as *Text 1*. There are no variables or Actions.

## 2. Let the agent explain the template

A question never changes the canvas: a safe first message on any template.

> Explain this template.

**What you see**:

- The layout, the frames and what they hold.
- That there are no variables or Actions.

![The agent's explanation of a template: its variables, layouts and Actions](chat-explain.png){.screenshot}

## 3. Give the frames names

Names like *Text 3* make every later request harder.

> Rename the frames to describe what they contain.

**What you see**:

- A list of proposed names, such as *Headline*, *Price* and *Lifestyle photo*.
- A question to confirm: renaming several things at once is one of the changes the agent [asks about first](/GraFx-Genie/design-agent/how-it-works/#the-agent-asks-before-it-breaks-something).

![The agent proposes new frame names and asks to confirm, with the Rename and Cancel choice chips](rename-proposal.png){.screenshot}

Confirm with the chip or type "yes", or type names of your own: "call the round shape *Badge*". In the Layers panel, every frame now has a name you can use in the chat.

## 4. Make the content editable

Variables are what end users fill in.

> Make the headline, the price and the lifestyle photo editable.

**What you see**:

- Two text variables for the headline and the price, linked to their frames. They hold the current text, so the design and text style stay the same.
- An image variable for the photo, on your environment's default media connector, such as GraFx Media.
- A reply that names each variable and the frame it fills. The Variables panel lists them.

![The agent's reply naming the new variables, with the Variables panel listing them](editable-content.png){.screenshot-full}

## 5. Add a toggle for the badge

A toggle is a boolean variable, such as *Show badge*, plus an Action that shows or hides the badge frames when it changes. The agent makes both.

> Add a toggle so end users can show or hide the discount badge.

**What you see**:

- The new Action, listed under the reply. Because Actions run for end users, the chat lists every Action the agent adds, changes or deletes.
- In the Actions panel: a regular Action, like one you write by hand.

![The agent's reply after adding a show-or-hide toggle, with the new Action listed under the reply](badge-toggle.png){.screenshot}

## 6. Add a social media layout

End users need the same promotion as a social media post.

> Add a 1080 × 1080 px social layout called *Social square*.

**What you see**:

- A child layout of the A4 layout, 1080 × 1080 px, that inherits its frames.
- An offer to rework the design when something is cut off or overlaps: a square is shorter than A4, so the inherited design rarely fits.

Accept the offer, or ask:

> Rework the design of *Social square* so everything fits.

A rework keeps your photo, variables and copy. The agent hides frames the square design does not use, such as the legal line, on that layout instead of deleting them. Select *Social square* in the Layouts panel to check.

![The Social square layout after the rework, with the agent's reply in the chat](social-square.png){.screenshot-full}

## 7. Make the layout responsive

Frames should hold together when you add sizes later, such as 1080 × 1350 px. Select *Social square*, then:

> Make this layout responsive.

**What you see**, in the line under your message:

- The agent anchors each frame by its role: the photo stretches, the logo stays in its corner, the headline shrinks long text to fit.
- It tries the layout at three other sizes on temporary layouts, fixes what does not hold, and removes them again.
- The layout itself keeps its size.

## 8. Undo a change

Undo is your safety net for everything the agent does. Press ++ctrl+z++ (++cmd+z++ on macOS) once.

**What you see**:

- Undo reverts the anchoring from step 7 in one go: each change the agent makes is one undo step.

Redo it, or ask again. When a result is off, undo and rephrase rather than asking for a fix on top.

## 9. Try it as an end user

Switch to **Run** mode and use the template the way end users will:

1. Change the headline and the price in the form.
2. Pick another photo.
3. Switch the badge off and on.
4. Switch between the A4 and *Social square* layouts.

![The template in Run mode, with the layout selector, the editable variables and the toggle in the form](run-mode.png){.screenshot-full}

Everything you built is a regular part of the template: variables, an Action, a layout and anchors. Edit it by hand, or keep going in the chat.

## What you learned

- **Ask first**: "explain this template" is a safe start.
- **Name things**: it makes every later request clearer.
- **Far-reaching changes**: the agent asks first, such as before renaming several frames.
- **Actions**: changed Actions are listed under the reply.
- **Undo**: each change is one undo step.

## Next steps

- [Work effectively](/GraFx-Genie/design-agent/work-effectively/): habits that get good results on your own templates.
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/) and [custom skills](/GraFx-Genie/design-agent/skills/): give the agent your brand and your way of working, once.
- [Guide: adapt an existing design](/GraFx-Genie/design-agent/adapt-a-design/): the same steps on your own design, with more layouts, animation and a DAM.
