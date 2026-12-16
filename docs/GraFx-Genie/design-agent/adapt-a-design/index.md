# Guide: turn an existing design into a Design System

In one conversation with the [Design Agent](/GraFx-Genie/design-agent/), a finished design becomes a template for end users in [GraFx Experience](/GraFx-Experience/).

The example: an in-store sign for prepackaged holiday meals, for print and digital displays.

## Before you start

- **Design**: open in the GraFx Studio workspace, imported from [Figma](/GraFx-Studio/convert/Figma/), [Adobe InDesign](/GraFx-Studio/convert/Adobe-InDesign/) or [Adobe Photoshop](/GraFx-Studio/convert/Adobe-Photoshop/), or built in GraFx Studio.
- **Brand Kit**: imported, with [descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/) on its elements.
- **Frame names**: recognizable, or you let the agent rename them.

Full checklist: [Prepare your template](/GraFx-Genie/design-agent/template-setup/).

## 1. Ask for a plan

Open the chat (GraFx Genie button, bottom of the left sidebar) and start with a question:

> How do I turn this design into a design system?

The agent proposes a plan, without changing anything yet:

- text frames to make editable;
- images to turn into image variables;
- promotional elements that need a toggle;
- frames to lock.

Adjust it in the chat: "the price is not editable here, it comes from the data source later".

## 2. Make the right things editable

> Make the lifestyle image, the headline and the deck editable. Lock the legal disclaimer so teams can't touch it.

The agent creates:

- an image variable, seeded with the current lifestyle photo when that photo is in the variable's connector;
- two text variables, with the current copy as default and the styling kept;
- a link from each variable to its frame;
- [constraints](/GraFx-Studio/concepts/constraints/) on the disclaimer frame.

Check the names and descriptions in the Variables panel. For your own naming or grouping, say so now, or put it in a [custom skill](/GraFx-Genie/design-agent/skills/).

## 3. Add layouts for the channels

> Add layouts for A4 and A3 portrait posters, and a Full HD landscape layout for the digital displays.

- **Size**: the agent adds layouts by [preset](/GraFx-Studio/guides/layouts/#reference-available-layout-preset-sizes) name or size.
- **Inheritance**: with the root layout selected, new layouts become its children and inherit its frames.
- **Check**: the agent looks at the smallest new layout and the one with the most different shape, and offers to rework one that breaks.

Landscape displays rarely suit a portrait arrangement:

> On the landscape layouts, put the image on the left and all other elements on the right.

The agent rearranges those layouts only. Check them in the Layouts panel; ++ctrl+z++ reverts the change.

## 4. Animate the digital layouts

> Add animations on the animated layouts.

Set the Full HD layout's intent to *digital animated* first, or let the agent do it: asked to animate a print or static layout, it asks before it switches the layout to animated. In a multi-page document, the agent switches no layout to animated: an animated layout shows only one page.

The agent replaces any earlier animation on the layout. Backgrounds show from start to end; other frames enter one after another. Fine-tune in the [timeline](/GraFx-Studio/guides/animate-frame/) or in the chat: "make the headline fade in later and loop the whole thing".

## 5. Add a choice and a toggle

> Add a dropdown so users can pick a badge: 25% off, 50% off, BOGO, BOGO 50.
> Add a toggle so users can show or hide the badge.

- **Dropdown**: a list variable, plus logic that swaps the badge artwork or copy.
- **Toggle**: a boolean variable, plus an Action that shows or hides the badge frame.

Both are regular Actions in the Actions panel, also listed under the chat reply.

## 6. Connect imagery to the DAM

> Link the lifestyle image to the *Campaigns/Approved* folder in our DAM.

The agent points the image variable at the media connector you name, or your environment's default, and, when the connector supports folders, limits it to that folder. End users can then pick another approved image.

## 7. Make it resize well (optional)

> Make this design resizable for end users, minimum 100 × 100 mm, keep the aspect ratio.

For a layout that must work in other proportions:

> Make this layout responsive.

The agent sets [anchors](/GraFx-Studio/concepts/anchoring/), auto-grow and copyfitting. It tests the layout at three other sizes on temporary layouts, then removes those. The layout keeps its size.

## 8. Test, then publish

1. In Run Mode, use the form as an end user: pick a layout, change the image, edit the headline and deck, choose a badge, toggle it off.
2. Ask "what did you change?" for a recap to paste into a handover note.
3. Save the template and make it available in GraFx Experience. A template built with the agent works like one built by hand.

## Variations

- **Several brands or a print palette**: "Switch to the *Print* theme on the print layouts" uses Brand Kit [themes](/GraFx-Brand-Kits/concepts/themes/).
- **Weekly offers from a sheet**: "Connect this template to the *Weekly offers* data source and match the columns to the variables" sets up batch output.
- **A quarterly campaign**: put the layout set, arrangement rules and naming in a [custom skill](/GraFx-Genie/design-agent/skills/). Steps 3 to 5 then become "prepare this design for the Spring campaign".
