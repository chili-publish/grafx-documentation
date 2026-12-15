# What you can ask the Design Agent

The [Design Agent](/GraFx-Genie/design-agent/) understands plain language; there is no command syntax to learn. This page lists what it can do, grouped by area of GraFx Studio, with example requests you can adapt. Where the agent asks a question or refuses something, that is noted too. For which GraFx Studio features the agent supports, see [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).

A few habits make every request land better:

- **Name the thing.** "Make the *Headline* frame editable" beats "make the text editable". The agent works with [frame, layout and variable names](/GraFx-Genie/design-agent/template-setup/#name-things-the-way-you-would-say-them). If you select a text frame on the canvas first, "change the copy to …" targets that frame.
- **Name the layout, or select it.** Changes apply to the selected layout unless you say otherwise: "on all landscape layouts …". In a multi-page document, the agent works on the selected page.
- **One intention per message** for predictable results; "and then" chains are fine for related steps.
- **Ask first if unsure.** "What would you change to make this a template?" costs nothing and gives you a plan to react to.

## Ask about the template and about GraFx Studio

| You want to | Say for example |
|---|---|
| Understand a template | "Explain this template", "How does this template work?" — the reply walks through the variables and where they appear, the layouts, and the Actions as trigger → effect, in plain language. |
| Inspect another template | "What's in template *Summer leaflet*?", "Which variables does the *Promo slot* component have?" — one other template or library component per request. |
| See what is on the canvas | "List the frames on this layout", "Which layouts does this template have?", "What variables exist?", "What data source is configured?" |
| Troubleshoot | "Why is the *Discount* variable not visible?", "Why does the headline overflow on the Story layout?" |
| Learn a Studio feature | "How do image variables work?", "What's the difference between layouts and pages?", "Walk me through anchoring", "Help me set up copyfitting myself" — answered from the GraFx documentation, with a link to the page. |
| Know what it did | "What did you change?" after a turn. |

## Layouts and pages

| You want to | Say for example | Notes |
|---|---|---|
| Add layouts | "Add an A4 portrait layout", "Add 1080×1080 px and 1080×1920 px layouts", "Add a layout called *Shelf talker*" | By your environment's [preset](/GraFx-Studio/guides/layouts/#reference-available-layout-preset-sizes) name, custom size in mm, inches or px, or name only. A new layout starts with its parent's size, unit and intent, and goes beside the selected layout. For variants of the selected layout, the agent asks whether they should be its child layouts or separate layouts under the root. A channel without a format ("the Facebook layouts") gets a question about which formats. |
| Rename, resize, change intent | "Rename *Layout 2* to *Instagram square*", "Make this layout 210 × 297 mm", "Set the intent of *Signage* to digital animated" | A resize changes only the side you name and moves no frames. When the new proportions unbalance the design, the agent offers to rework it. |
| Hide a layout from end users | "Hide the *Master* layout in Run Mode" | |
| Delete layouts | "Delete the *Test* layout", "Delete all child layouts" | The root layout is never deleted. |
| Bleed | "Set 3 mm bleed on all print layouts", "Set the top bleed to 5 mm" | Print layouts only. On a digital layout, the agent says it is digital and offers to switch it to print. |
| Copy settings | "Apply the settings of *A4 portrait* to this layout" | The agent says what was copied and what wasn't, and checks a layout whose size changed. |
| Rework the arrangement | "On the landscape layouts, put the image on the left and the rest on the right", "Rearrange this layout for the Story format" | |
| Make resizable for end users | "Make this design resizable for end users, minimum 100 × 100 mm, keep the aspect ratio" | See [layout size constraints](/GraFx-Studio/concepts/layout-size-constraints/). |
| Pages | "Add a page", "Duplicate page 1", "Hide page 3", "Move page 3 to the front", "Go to page 2" | Pages are physical sheets, not layouts. Page changes need a print layout: with a digital layout selected, the agent changes no pages and offers to select a print layout. The reply says which pages a change touched. |
| Move or copy frames between pages | "Move the logo to page 2", "Put this footer on every page" | A moved frame keeps its name, content, styling and constraints. Copies of text that shows a variable follow that variable; for plain text, the agent offers to turn it into one variable first. |

## Frames

| You want to | Say for example | Notes |
|---|---|---|
| Add frames | "Add a text frame for the subhead under the headline", "Add an image frame 80 × 80 mm top-right", "Add a QR code bottom-right, 20 mm", "Add a shape behind the price" | Text, image, shape and barcode frames. Without a position, a new frame goes where its role usually goes when that spot is free (a logo top-left, a barcode bottom-right), else in free space. Other frames stay where they are. New text gets one of the template's paragraph styles, picked by its role. |
| Style shapes | "Make the badge shape *Price Red* with a 2 mm white stroke and 4 mm corner radius" | Fill, stroke and corner radius apply to shape frames. Colors come from the Brand Kit unless you name another. |
| Clip an image | "Clip the lifestyle image to a circle" | Circle, ellipse, rounded, polygon, rectangle, or none. |
| Order | "Bring the logo to the front", "Send the background one step back" | |
| Lock and constrain | "Lock the legal disclaimer so users can't move, resize or edit it", "Allow inline text editing on the headline" | Text that a variable fills is edited in the form, not on the canvas; the agent says so and applies the rest of the request. See [constraints](/GraFx-Studio/concepts/constraints/). |
| Show or hide per layout | "Hide the QR code on the digital layouts" | If hiding leaves a gap, the agent asks whether to rework the layout around what is left or keep the gap. |
| Delete | "Delete the *Old badge* frame" | Asks first when an Action refers to the frame. |
| Rename | "Rename the frames to describe what they contain" | Actions that use the old names are updated. The agent lists the new names and asks before renaming several things at once, or something that display names or data source columns use. |

## Text

| You want to | Say for example | Notes |
|---|---|---|
| Change copy | "Change the headline to *Holiday meals, ready to go*", "Add a paragraph about delivery under the body copy" | Selected text frame when none is named. The text keeps its paragraph styles. |
| Format | "Make the headline 48 pt, centered, in *Fresh Green*", "Apply the *Legal* paragraph style to the footer" | Text and its styles are the same on every layout. For text that must differ on one layout, the agent offers a copy of the frame for that layout. |
| Turn text into a variable | "Turn the word *Christmas* in the headline into a variable", "Make the headline, subhead and body editable" | Keeps the current styling; the current text becomes the default. |

## Variables

| You want to | Say for example | Notes |
|---|---|---|
| Create | "Create a short text variable *Store name*", "Create an image variable *Lifestyle* linked to the *Campaigns/Approved* folder in Bynder", "Add a dropdown *Discount badge* with the options 25% off, 50% off, BOGO, BOGO 50" | An image variable uses the environment's default media connector, such as GraFx Media, unless you name another. |
| Make frames editable | "Make the lifestyle image, headline and deck editable", "Turn the *Logo* frame into an image variable" | A text variable starts with the current text. An image variable starts with the current image when that image is in the variable's media connector. |
| Link | "Link the *Lifestyle* variable to the *Hero* image frame" | Changing the variable then updates the frame. |
| Change settings | "Make *Headline* required", "Set the default of *Store name* to *Ghent*", "Rename *txt_1* to *Subhead*", "Change the display name of *Discount badge* to *Promotion*" | |
| Describe | "Add a description to each variable that says where it appears" | Descriptions are also read by GraFx Genie, see [variable descriptions](/GraFx-Studio/guides/template-variables/define/#description). |
| Group | "Put the price variables in a group called *Prices*", "Dissolve the *Misc* group" | If a matching group exists, say whether to reuse it; the agent asks when unsure. |
| Show a variable conditionally | "Only show *Discount* when *Show badge* is on", "Show *Store name* on the print layouts only" | A variable's own visibility settings, no Action needed. |
| Delete | "Delete the *Old price* variable", "Delete all variables" | Asks first when an Action refers to the variable, or when you delete every variable. |

## Actions and logic

| You want to | Say for example | Notes |
|---|---|---|
| Add logic | "Add a toggle so users can show or hide the badge", "Hide the *Discount badge* frame when *Discount* is empty", "Switch to the *Print* theme when a print layout is selected" | The agent writes the Action and checks that every frame, variable and layout it names exists. Actions run only in Run mode, so the agent also sets the canvas to what the Action shows for the current values. |
| Change logic | "Change action *Toggle badge* to also hide the price strike-through", "Merge the two badge actions into one" | Updates the script; name and triggers when you ask. Two Actions with the same name make the agent ask which one. A merged Action keeps the triggers of both. |
| List, find, delete | "Which actions are there?", "What refers to the *Badge* frame?", "Delete the *Test* action" | |

Every Action a turn adds, changes or deletes is listed under the agent's reply.

## Responsiveness, anchoring and copyfitting

| You want to | Say for example | Notes |
|---|---|---|
| Make a layout responsive | "Make this layout responsive" | The agent anchors every frame by its role (a background stretches, a logo stays in its corner, body text grows down), then tries the layout at three other sizes and corrects what does not hold. Text and styles stay as they are, and the layout keeps its own size. |
| Specific behavior per layout | "Pin the logo to the top-left on all layouts", "Let the body copy grow with its content", "Copyfit the headline on the Story layout" | Anchor (pin/stretch), [auto-grow](/GraFx-Studio/guides/text-frame/), copyfit. |

## Animation

| You want to | Say for example | Notes |
|---|---|---|
| Animate a layout | "Add animations on the animated layouts", "Animate the Full HD layout: fade in the headline, slide the promo slots in from the right, 8 seconds" | Animated layouts only: on a print or static layout, the agent asks before it switches the layout to digital animated. "Animate it" builds the whole animation and replaces the earlier one: backgrounds show from start to end, the other frames enter one after another, and the timeline is 5 s unless you give a length. In a multi-page document, no layout is switched to animated. |
| Change part of an animation | "Make the headline fade in later", "Add a 2 s outro to the logo" | Only what you name changes. When a change does not fit the timeline, the agent asks before it extends it. |
| Reset | "Remove the animation from this layout" | |

See [Animation](/GraFx-Studio/concepts/animation/).

## Brand Kit, colors and styles

| You want to | Say for example | Notes |
|---|---|---|
| Themes | "What themes does this kit have?", "Switch to the *Print* theme" | |
| Media | "What logos and images are in the brand kit?", "Place the logo top-left" | Answers quote the [descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/). |
| Use a color | "Make the headline red", "Use our Pantone 485 for the badge" | A color in words is the kit color of that hue, and an exact value links the kit color that has it. A Pantone or spot color is the template's color of that name; when there is none, the agent asks you to add it in GraFx Brand Kits. |
| Colors | "What colors are on this template?", "Add a color *Primary* #F40009", "Change *Accent* to #FFB400", "Delete the unused colors" | The agent asks first: *Add it here on the template* or *Skip, I'll do it in GraFx Brand Kits*. |
| Text styles | "Create a paragraph style *Price*, 36 pt bold right-aligned", "Change the *Body* style to 10 pt", "List the character styles" | The agent asks first, as for colors. |
| Apply a Brand Kit | "Apply the *Spring* Brand Kit to this template" | One of your environment's kits. It replaces the template's Brand Kit, so the agent asks first when the template already has one. |

Colors and styles the agent picks come from the template's Brand Kit, linked so they follow it. A color or style you create or change in the chat is a one-off change to this template; to keep every template on the kit the same, manage them in [GraFx Brand Kits](/GraFx-Brand-Kits/).

## Components

| You want to | Say for example | Notes |
|---|---|---|
| Place | "Add the *Promo slot* component five times in a grid in the bottom half", "Place the *Discount badge* top-right of the product image" | Resolved by name, Brand Kit first, then the environment's components. When several match, chips let you pick; a component that is only in the library is placed only after you agree. |
| Map fields | "Map the badge's *Discount* field to the *Discount* variable", "Map the promo slot fields to template variables" | The agent creates a template variable per field and links it, or links a field to the variable you name. Mapped fields stay linked. |

See [Components](/GraFx-Studio/concepts/components/) and [variable mapping](/GraFx-Studio/concepts/component-mapping/).

## Media and connectors

| You want to | Say for example | Notes |
|---|---|---|
| Which connectors exist | "Which media connectors are available?", "Which data connectors can I use?" | |
| Place an image | "Put the breakfast photo from the brand kit in the hero frame" | The fit mode follows the kind of image: Smart Crop for a lifestyle photo, Fit for a product shot, logo or illustration, Fill for a background. Images come from the Brand Kit or a media connector, not from a web address. |
| Link imagery | "Link the lifestyle image to the *Campaigns/Approved* folder in our DAM", "Let users pick the product photo, starting with the white sneaker" | Creates an image variable on the media connector you name, or the environment's default one, limited to that folder when the connector supports folders, with a default image when one is known. The folder can follow another variable, such as a brand list. |

See [Guide: let end users pick images from a folder](/GraFx-Genie/design-agent/image-variables/).

## Data source and batch output

| You want to | Say for example | Notes |
|---|---|---|
| Set up | "Connect this template to our *Weekly offers* data source", "Set up batch output with this Google Sheet: …" | The agent uses your environment's data connector, or asks which one when there are several, and asks for each setting you did not give, such as the sheet's address. It then matches columns to variables by name: a variable that nearly matches a column takes the column's name and keeps its old name as its label, so end users see no change. For columns with no variable, it asks *Create them* or *Skip*. After that, use Run Mode to step through records. |
| Inspect, remove | "What data source is on this template?", "Turn off batch output" | |

See [Guide: set up batch output](/GraFx-Genie/design-agent/data-source/) and [Connectors for Data](/GraFx-Studio/concepts/connectors-data/).

## Copy from another template

| You want to | Say for example | Notes |
|---|---|---|
| Reuse pieces | "Copy the *Price* variable and its action from *Summer leaflet*", "Copy the layouts from template *Master formats*", "Copy the frames of the *Promo slot* component onto this layout" | Variables, layouts, frames, animations and Actions, from one other template or library component per request, with what they need, such as an Action's variables. Frames are scaled to fit the layout and centered. When a name already exists in this template, the agent asks *Use existing* or *Copy as new*. The reply says what came across, what was renamed or scaled, and what didn't. An ambiguous template name gives you chips. |

See [Guide: copy from another template or component](/GraFx-Genie/design-agent/copy-from-template/).

## Generate a design

| You want to | Say for example | Notes |
|---|---|---|
| Design a page | "Create a leaflet page with five promo slots, a lifestyle image in the background, a headline at the top and a footer with the disclaimer", "Design a vertical web banner with one promo slot and no lifestyle image", "Design a tri-fold menu", "A business card, front and back" | Uses the template's Brand Kit: its text styles, colors, media and logo, with no new colors or styles. On a template without a Brand Kit, the agent first proposes a kit from your environment. A named format uses your environment's preset; otherwise print gets mm and a 3 mm bleed, and screens get px. A folded piece gets equal panels, a front and back two pages. A photo the kit can't supply gets an empty, named image frame for you to fill. |
| Iterate | "Add the brand logo top-left", "Make the headline bigger and move the promo slots down", "Use the breakfast lifestyle image instead", "Make it look better" | On a design it made in this conversation, the agent makes room by moving the fewest frames. Vague feedback gets a look at the layout first, then a fix. |
| Redesign | "Redesign this layout", "Rework the Story layout around the photo" | Keeps your photos, variables and copy. Frames the new design doesn't use are hidden on that layout, never deleted. |

See the [design from scratch guide](/GraFx-Genie/design-agent/design-from-scratch/).

## Session

| You want to | Do |
|---|---|
| Stop a running turn | Click **Stop**. What already landed stays; the request returns to the text box. |
| Undo a change | ++ctrl+z++ / ++cmd+z++, one step per change the agent made. |
| Repeat an earlier prompt | ++up++ / ++down++ in the text box. |
| Start over | Choose **Clear chat history** in the **…** menu at the top of the chat. Your template is not changed. |
