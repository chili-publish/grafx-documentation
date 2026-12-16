# What you can ask the Design Agent

Ask the [Design Agent](/GraFx-Genie/design-agent/) in plain language; there is no command syntax. For what it supports, see [Capabilities](/GraFx-Genie/design-agent/capabilities/).

Two habits help every request:

- **Name the thing**: "Make the *Headline* frame editable" beats "make the text editable". See [name things the way you would say them](/GraFx-Genie/design-agent/template-setup/#name-things-the-way-you-would-say-them).
- **Select the layout and page**: changes apply to the selected layout, and in a multi-page document to the selected page, unless you name others: "on all landscape layouts …".

For more habits, such as one intention per message, see [Work effectively](/GraFx-Genie/design-agent/work-effectively/).

## Ask about the template and about GraFx Studio

| You want to | Say for example | Notes |
|---|---|---|
| Understand a template | "Explain this template" | Variables and where they appear, layouts, and Actions as trigger and effect. |
| Inspect another template | "What's in template *Summer leaflet*?" | One other template or library component per request. |
| See what is on the canvas | "List the frames on this layout", "What variables exist?" | |
| Troubleshoot | "Why is the *Discount* variable not visible?" | |
| Learn a GraFx Studio feature | "How do image variables work?" | The agent answers from the GraFx documentation and links the page. |
| Get a plan | "What would you change to make this a template?" | A plan to react to. |
| Know what it did | "What did you change?" | |

## Layouts and pages

| You want to | Say for example | Notes |
|---|---|---|
| Add layouts | "Add an A4 portrait layout", "Add a 1080 × 1920 px layout" | By [preset](/GraFx-Studio/guides/layouts/#reference-available-layout-preset-sizes) name, custom size (mm, inches or px), or name only. A layout added by name only takes its parent's size, unit and intent. |
| Rename, resize, change intent | "Make this layout 210 × 297 mm" | A resize changes only the side you name and moves no frames. If the design no longer fits, the agent offers to rework it. |
| Hide a layout from end users | "Hide the *Default* layout in Run Mode" | |
| Delete layouts | "Delete all child layouts" | The agent never deletes the root layout. |
| Bleed | "Set 3 mm bleed on all print layouts" | Print layouts only. On a digital layout, the agent offers to switch it to print. |
| Copy settings | "Apply the settings of *A4 portrait* to this layout" | The agent says what was copied and what wasn't, and checks a layout whose size changed. |
| Rework the arrangement | "On the landscape layouts, put the image on the left" | |
| Make resizable for end users | "Make this design resizable, minimum 100 × 100 mm" | See [layout size constraints](/GraFx-Studio/concepts/layout-size-constraints/). |
| Pages | "Add a page", "Move page 3 to the front" | Pages are physical sheets, not layouts, and need a print layout: on a digital one, the agent changes no pages and offers to select a print layout. The reply names the pages it changed. |
| Move or copy frames between pages | "Put this footer on every page" | Copied text that shows a variable follows it. For plain text, the agent offers after the copy to make it one variable. |

The agent asks when you add:

- **Variants of the selected layout**: child layouts, or separate layouts under the root?
- **A channel without a format**, such as "the Facebook layouts": which formats?

## Frames

| You want to | Say for example | Notes |
|---|---|---|
| Add frames | "Add an image frame 80 × 80 mm top-right", "Add a QR code bottom-right" | Text, image, shape and barcode frames. Without a position, a frame goes where its role usually goes, such as a logo top-left, if that spot is free; else in free space. Other frames stay put. |
| Style shapes | "Make the badge shape *Price Red* with a 2 mm white stroke" | Fill, stroke and corner radius, on shape frames. Colors come from the Brand Kit unless you name another. |
| Clip an image | "Clip the lifestyle image to a circle" | Circle, ellipse, rounded, polygon, rectangle, or none. |
| Order | "Bring the logo to the front" | |
| Lock and constrain | "Lock the legal disclaimer so users can't move, resize or edit it" | End users edit text that a variable fills in the form, not on the canvas: the agent says so and does the rest. See [constraints](/GraFx-Studio/concepts/constraints/). |
| Show or hide per layout | "Hide the QR code on the digital layouts" | If that leaves a gap, the agent asks: rework the layout, or keep the gap. |
| Delete | "Delete the *Old badge* frame" | Asks first when an Action refers to the frame. |
| Rename | "Rename the frames to describe what they contain" | Actions follow the new names. The agent lists them, and asks first when it renames several things, or names that Actions, display names or data source columns use. |

## Text

| You want to | Say for example | Notes |
|---|---|---|
| Change copy | "Change the headline to *Holiday meals, ready to go*" | Without a frame name, the selected text frame. Paragraph styles stay. |
| Format | "Make the headline 48 pt, centered, in *Fresh Green*" | Text and styles are the same on every layout. For text that must differ on one layout, the agent offers a copy of the frame. |
| Turn text into a variable | "Turn the word *Christmas* in the headline into a variable" | Keeps the styling; the current text becomes the default. |

## Variables

| You want to | Say for example | Notes |
|---|---|---|
| Create | "Create a short text variable *Store name*", "Add a dropdown *Discount badge* with 25% off, 50% off, BOGO" | |
| Make frames editable | "Make the lifestyle image, headline and deck editable" | A text variable starts with the current text. An image variable uses the default media connector unless you name another, and starts with the current image if it is in that connector. |
| Link | "Link the *Lifestyle* variable to the *Hero* image frame" | Changing the variable then updates the frame. |
| Change settings | "Make *Headline* required", "Change the display name of *Discount badge* to *Promotion*" | |
| Describe | "Add a description to each variable that says where it appears" | GraFx Genie also reads [variable descriptions](/GraFx-Studio/guides/template-variables/define/#description). |
| Group | "Put the price variables in a group called *Prices*" | If a matching group exists, say whether to reuse it; the agent asks when unsure. |
| Show a variable conditionally | "Only show *Discount* when *Show badge* is on" | Uses the variable's own visibility settings, no Action. |
| Delete | "Delete the *Old price* variable" | Asks first when an Action refers to the variable, or before it deletes every variable. |

## Actions and logic

| You want to | Say for example | Notes |
|---|---|---|
| Add logic | "Hide the *Discount badge* frame when *Discount* is empty" | Actions run only in Run mode, so the agent also sets the canvas to what the Action shows for the current values. |
| Change logic | "Change action *Toggle badge* to also hide the price strike-through", "Merge the two badge actions" | Name and triggers change only when you ask. With two Actions of the same name, the agent asks which one. A merged Action keeps both triggers. |
| List, find, delete | "What refers to the *Badge* frame?", "Delete the *Test* action" | |

The chat lists every Action a turn adds, changes or deletes under the reply.

## Responsiveness, anchoring and copyfitting

| You want to | Say for example | Notes |
|---|---|---|
| Make a layout responsive | "Make this layout responsive" | The agent anchors every frame by its role, tries three other sizes and fixes what breaks. Text, styles and the layout's size stay. |
| Specific behavior per layout | "Pin the logo to the top-left on all layouts", "Copyfit the headline on the Story layout" | Anchor (pin/stretch), [auto-grow](/GraFx-Studio/guides/text-frame/), copyfit. |

## Animation

| You want to | Say for example | Notes |
|---|---|---|
| Animate a layout | "Animate it", "Animate the Full HD layout: fade in the headline, 8 seconds" | Animated layouts only. The agent asks before it switches a print or static layout to digital animated, and switches none in a multi-page document. |
| Change part of an animation | "Make the headline fade in later" | Only what you name changes. The agent asks before it extends the timeline. |
| Reset | "Remove the animation from this layout" | |

"Animate it" builds the whole animation and replaces the earlier one:

- **Backgrounds**: show from start to end.
- **Other frames**: enter one after another.
- **Length**: 5 s, unless you give one.

See [Animation](/GraFx-Studio/concepts/animation/).

## Brand Kit, colors and styles

| You want to | Say for example | Notes |
|---|---|---|
| Themes | "Switch to the *Print* theme" | |
| Media | "What logos are in the brand kit?" | Answers quote the [descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/). |
| Use a color | "Make the headline red", "Use our Pantone 485 for the badge" | Words get the matching kit color. An exact value is used as given, and linked to a kit color only when one has that exact value. For a Pantone or spot color the template lacks, the agent asks you to add it in GraFx Brand Kits. |
| Colors | "Add a color *Primary* #F40009", "Delete the unused colors" | The agent asks first: *Add it here on the template* (or *Change it here…*, *Delete it here…*) or *Skip, I'll do it in GraFx Brand Kits*. |
| Text styles | "Create a paragraph style *Price*, 36 pt bold" | The agent asks first, as for colors. |
| Apply a Brand Kit | "Apply the *Spring* Brand Kit to this template" | One of your environment's kits. It replaces the template's kit, so the agent asks first when there is one. |

A color or style you change in the chat applies to this template only. To change it for every template on the kit, use [GraFx Brand Kits](/GraFx-Brand-Kits/): templates pick it up at their next [sync](/GraFx-Studio/guides/brandkits/#keep-a-brand-kit-in-sync). See [Brand Kit first](/GraFx-Genie/design-agent/how-it-works/#brand-kit-first).

## Components

| You want to | Say for example | Notes |
|---|---|---|
| Place | "Add the *Promo slot* component five times in a grid in the bottom half" | The agent finds it by name: Brand Kit first, then your environment. When several match, you pick from chips. It places a component that is only in the library after you agree. |
| Map fields | "Map the promo slot fields to template variables" | The agent creates and links a template variable per field, or links the variable you name. Mapped fields stay linked. |

See [Components](/GraFx-Studio/concepts/components/) and [variable mapping](/GraFx-Studio/concepts/component-mapping/).

## Media and connectors

| You want to | Say for example | Notes |
|---|---|---|
| Which connectors exist | "Which media connectors are available?" | |
| Place an image | "Put the breakfast photo from the brand kit in the hero frame" | The fit mode follows the image: Smart Crop for a lifestyle photo, Fit for a product shot, logo or illustration, Fill for a background. Images come from the Brand Kit or a media connector, not a web address. |
| Link imagery | "Link the lifestyle image to the *Campaigns/Approved* folder in our DAM" | Creates an image variable on the named or default media connector, limited to the folder if the connector supports folders. The folder can follow another variable, such as a brand list. |

See [Guide: let end users pick images from a folder](/GraFx-Genie/design-agent/image-variables/).

## Data source and batch output

| You want to | Say for example | Notes |
|---|---|---|
| Set up | "Set up batch output with this Google Sheet: …" | Uses your environment's data connector, or asks which one when there are several. The agent asks for each setting you did not give, such as the sheet's address. |
| Inspect, remove | "What data source is on this template?", "Turn off batch output" | |

The agent then matches columns to variables by name:

- **Near match**: the variable takes the column's name. Without a label, it gets its old name as its label, so end users see no change.
- **Column without a variable**: the agent asks *Create them* or *Skip*.

Then use Run Mode to step through records. See [Guide: set up batch output](/GraFx-Genie/design-agent/data-source/) and [Connectors for Data](/GraFx-Studio/concepts/connectors-data/).

## Copy from another template

| You want to | Say for example | Notes |
|---|---|---|
| Reuse pieces | "Copy the *Price* variable and its action from *Summer leaflet*", "Copy the layouts from template *Default formats*", "Copy the frames of the *Promo slot* component onto this layout" | Variables, layouts, frames, animations and Actions, with what they need, from one other template or library component per request. |

- **Frames**: the agent scales them to fit the layout and centers them.
- **Name already in this template**: the agent asks *Use existing* or *Copy as new*.

For how each kind comes across and what the reply tells you, see [Guide: copy from another template or component](/GraFx-Genie/design-agent/copy-from-template/).

## Generate a design

| You want to | Say for example | Notes |
|---|---|---|
| Design a page | "Design a tri-fold menu", "A business card, front and back" | Uses the template's Brand Kit: its text styles, colors, media and logo, with no new colors or styles. |
| Iterate | "Make the headline bigger", "Make it look better" | On a design it made in this conversation, the agent makes room by moving the fewest frames. For vague feedback, it looks at the layout first. |
| Redesign | "Rework the Story layout around the photo" | Keeps your photos, variables and copy. The agent hides frames the new design doesn't use on that layout, and never deletes them. |

How the agent sets up a design:

- **No Brand Kit**: the agent first proposes a kit from your environment.
- **Size**: a named format uses your environment's preset. Otherwise, print gets mm and a 3 mm bleed, and screens get px.
- **Folds and sides**: a folded piece gets equal panels; a front and back become two pages.
- **Missing photos**: a photo the kit can't supply gets an empty, named image frame for you to fill.

See the [design from scratch guide](/GraFx-Genie/design-agent/design-from-scratch/).

## Session

| You want to | Do |
|---|---|
| Stop a running turn | Click **Stop**. Your request returns to the text box. |
| Undo a change | ++ctrl+z++ / ++cmd+z++. Everything the agent changed can be undone. |
| Repeat an earlier prompt | ++up++ / ++down++ in the text box. |
| Start over | **Clear chat history** in the **…** menu. Your template stays as it is. |

See [Stop and undo](/GraFx-Genie/design-agent/how-it-works/#stop-and-undo).
