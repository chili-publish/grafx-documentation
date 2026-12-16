# Capabilities

- **Supported**: the agent can read and change it. The note says how, where that matters.
- **Not supported**: the agent can't do it, for the reason in the note. Ask for it and the agent says so; make the change by hand in GraFx Studio.

## Working with the Design Agent

| Feature | Status | Notes |
| --- | --- | --- |
| Explain a template | Supported | Variables and where each is used, layouts and Actions, in plain words. |
| Answer how-to questions | Supported | From the GraFx documentation, with a link. A question doesn't change the template. |
| Undo a change | Supported | Everything the agent changes can be undone with ++ctrl+z++ (++cmd+z++ on macOS). |
| Replies in your language | Supported | The choice chips that confirm a change are in English; type your answer in your own language. |

See [How the Design Agent works](/GraFx-Genie/design-agent/how-it-works/).

## Layouts and pages

| Feature | Status | Notes |
| --- | --- | --- |
| Create, duplicate and delete layouts | Supported | New layouts go beside the selected one. For variants, the agent asks: child or separate layouts. |
| Duplicate or move a layout under another parent | Not supported | GraFx Studio duplicates and moves layouts only within one parent. |
| Layout name, display name, size and intent | Supported | Including your environment's presets, such as "A4", and hiding a layout from end users. |
| Bleed | Supported | In new print designs, edge art runs into the bleed. On digital layouts, the agent offers to switch to print. |
| End-user resizable layouts | Supported | Unless you set limits: 50% to 200% of the width, ratio locked. |
| Inherited and overridden layout settings | Supported | |
| Inherited and overridden frame properties per layout | Supported | Position, size, visibility, anchoring, auto-grow and copyfitting. |
| Layout fill color | Supported | |
| Layout private data | Not supported | Private data belongs to integrations. |
| Pages: add, remove, duplicate, reorder, show and hide | Supported | Print layouts only. On a digital layout, the agent offers to select a print one. |
| Multi-page documents | Supported | Works on the selected page, or asks which. Asks before resizing, as every page changes. |
| Move or copy a frame to other pages | Supported | A moved frame keeps its content, styling, name and end-user permissions. |
| Copy layout settings to other layouts | Supported | The agent says what was and wasn't copied. |

## Frames

| Feature | Status | Notes |
| --- | --- | --- |
| Text frames | Supported | New text gets a paragraph style by its role. |
| Image frames | Supported | Smart Crop for lifestyle photos; Fit for product shots, logos and illustrations; Fill for backgrounds. |
| Images from a web address | Not supported | For security, images come only from the Brand Kit or a media connector. |
| Shape frames | Supported | Rectangles, ellipses, polygons with 3 to 20 sides, and custom shapes. |
| Barcode frames | Supported | Including QR codes. End users can change the value through a variable. |
| Component frames | Supported | See [Components](#components). |
| Move, resize and rotate frames | Supported | |
| Duplicate and delete frames | Supported | Asks first when a delete would break an Action or remove every frame. |
| "This frame" and the selection | Supported | Means the one selected frame; otherwise the agent asks which. |
| Fill, stroke, corner radius and opacity | Supported | Brand Kit colors, unless you name another. |
| Gradients | Supported | Linear, from the Brand Kit or made from two kit colors. |
| Drop shadows | Supported | |
| Clip an image to a shape | Supported | |
| Stacking order | Supported | |
| Show and hide frames per layout | Supported | |
| Anchoring, auto-grow and copyfitting | Supported | |
| Make a whole design responsive | Supported | Anchors each frame by its role, then tests three other sizes. The layout keeps its size. |
| Manual image crop | Not supported | GraFx Studio crops only by hand. The agent uses Fit, Fill or Smart Crop. |
| Rename frames | Supported | Asks first when it renames several things, or a name that Actions use, then updates those Actions. |

## Text

| Feature | Status | Notes |
| --- | --- | --- |
| Write and format text | Supported | Changes to words, size, font, color, alignment or line height keep each paragraph's style. |
| Insert a variable into text | Supported | |
| Fix text that overflows its frame | Supported | |
| Text that differs per layout | Not supported | Text and styles are the same on every layout. The agent offers a copy of the frame for that layout. |

## Variables

| Feature | Status | Notes |
| --- | --- | --- |
| Single-line and multi-line text variables | Supported | |
| Make text or an image editable | Supported | Creates a variable that holds the current text or image; the frame keeps its style. |
| Image variable | Supported | On your environment's default media connector, unless you name another. |
| Image variable: limit to a folder | Supported | When the connector supports folders. The folder can follow another variable. See [Guide: let end users pick images from a folder](/GraFx-Genie/design-agent/image-variables/). |
| Image variable: default image | Supported | From your request, or the frame's image when the variable's connector holds it. Otherwise empty until an end user picks one. |
| Image variable: upload and browse settings | Supported | |
| Single-select list variable | Supported | Keeps the display names of list items. |
| Boolean variable | Supported | |
| Number variable | Supported | Including minimum, maximum, decimals, stepper and separators. |
| Date variable | Supported | Including display format, date range and excluded days. |
| Variable groups | Supported | |
| Variable properties | Supported | Required, read-only, label, help text, placeholder, prefix and suffix. |
| Variable descriptions | Supported | Added to a new variable when its purpose is clear. |
| Display names for variables and list items | Supported | |
| Rename variables and variable groups | Supported | Asks first when it renames several things, or when Actions, display names or data source columns use the name. |
| Merge and duplicate variables | Supported | Merging updates the Actions that read the old variables. |
| Variable visibility conditions | Supported | On all layouts or some, or only when other variables have given values. |
| Variable private data | Not supported | Private data belongs to integrations. |

## Actions

| Feature | Status | Notes |
| --- | --- | --- |
| Create, change and delete Actions | Supported | Checks that every frame, variable and layout an Action names exists. |
| See which Actions changed | Supported | Listed under the reply: added, changed or deleted. |
| Show and hide frames with a toggle or a list | Supported | Actions run only in Run mode, so the agent also sets the canvas to what the Action shows for the current values. |
| Check which Actions refer to a frame or variable | Supported | Asks before a delete that would break an Action, and before a rename an Action uses. After the rename, it updates the Action for you. |
| Merge Actions | Supported | The merged Action keeps every trigger. |
| Rename Actions | Supported | |
| Switch a Brand Kit theme from an Action | Supported | |

## Brand Kit

| Feature | Status | Notes |
| --- | --- | --- |
| Use the Brand Kit by default | Supported | Paragraph styles by role, and linked kit colors for fills and strokes. |
| Colors | Supported | Including descriptions. Asks before adding, changing or deleting a template color. |
| Spot and Pantone colors | Supported | Uses the template's color by that name. If there isn't one, asks you to add it in GraFx Brand Kits. |
| Fonts | Supported | Through paragraph and character styles, or by name on top of a style. |
| Media | Supported | Including descriptions. Uses an image only when what it shows suits the design. |
| Paragraph and character styles | Supported | Including descriptions. Asks before adding, changing or deleting a style. |
| Components | Supported | Including descriptions. Places a library-only component after you confirm. |
| Themes | Supported | By name. |
| Apply a Brand Kit | Supported | One of your environment's kits, by name. Asks first if the template has one. |
| Propose a Brand Kit | Supported | Before it designs on a template without one, proposes a kit that fits your request, and applies it when you agree. |

## Components

| Feature | Status | Notes |
| --- | --- | --- |
| Place a component | Supported | Brand Kit first. Places a library-only component after you confirm. |
| Map component variables to template variables | Supported | One template variable per field, grouped per component, or a link to a variable you name. |
| Edit a component in the component workspace | Supported | Asks before a change that could break the templates that use it. |
| Layout switching in a component | Supported | For layouts of different shapes, offers an Action that switches to the best fit. |
| "Available for mapping" | Supported | |
| Reach inside a component frame from an Action | Not supported | An Action reaches only the template variables linked to the component's fields. |
| Pages, nested components, data sources, list variables, animation, bleed, private data, user interface settings, frame constraints, end-user resizing, variable visibility conditions and output in a component | Not supported | A component can't hold these; the template that places it sets them. |

## Animation

| Feature | Status | Notes |
| --- | --- | --- |
| Animate a layout | Supported | Only animated layouts animate. Asks before switching a print or static layout; never in a multi-page document. |
| Change part of an animation | Supported | Only what you name changes. Asks before lengthening the timeline. |
| Copy animations from another template | Supported | Per layout, onto the frames with the same name. |

## Data and output

| Feature | Status | Notes |
| --- | --- | --- |
| Data source and data connectors | Supported | One of your environment's data connectors; asks for its settings. See [Guide: set up batch output](/GraFx-Genie/design-agent/data-source/). |
| Match data source columns to variables | Supported | A near match takes the column's name; without a label, its old name becomes its label. Asks before creating variables for other columns. |
| Create a data connector or its credentials | Not supported | Admins set up connectors and their sign-in in CHILI GraFx. |

## Design

| Feature | Status | Notes |
| --- | --- | --- |
| Generate a design from a prompt | Supported | Uses the Brand Kit's styles, colors and logo, and adds no new ones. Print or screen follows from the piece. |
| Folded and two-sided pieces | Supported | Equal panels for a tri-fold or bi-fold. A front and back become two pages. |
| Adapt a design to another format | Supported | Checks the two new layouts most at risk; offers to rework any that break. |
| Redesign or rebalance a design | Supported | Keeps your photos, variables and copy. Hides unused frames instead of deleting them. |
| Check a design visually | Supported | |
| Text contrast check | Supported | Below 3:1 on what's behind it, the agent recolors text it colored, or offers a fix for text you colored. |
| Empty photo frames | Supported | A photo the Brand Kit can't supply gets an empty, named image frame for you to fill. |
| Placeholder facts | Supported | Names, addresses, phone numbers, prices and dates you don't give get obvious placeholders. |
| Copy from another template or library component | Supported | Variables, layouts, frames, animations and Actions, one source per request. See [Guide: copy from another template](/GraFx-Genie/design-agent/copy-from-template/). |
| End-user editing constraints | Supported | End users change text that a variable fills in the form, not on the canvas. |

## Custom skills

| Feature | Status | Notes |
| --- | --- | --- |
| Custom skills | Supported | Applies each skill whose description fits, up to 40,000 characters of instructions in total. See [custom skills](/GraFx-Genie/design-agent/skills/). |
| Export and import skills between environments | Supported | See [Manage skills](/CHILI-GraFx/guides/manage-skills/#export-and-import-skills). |
| Check custom skills for conflicts | Not supported | |

## Administration

| Feature | Status | Notes |
| --- | --- | --- |
| Opt out per environment | Supported | See [Availability and usage](/GraFx-Genie/design-agent/manage/). |
| Usage report | Not supported | Ask your Account Manager where you stand. |

## Outside the Design Agent's scope

The Design Agent works on the open template. By design, it doesn't handle:

- **Output**: generating output, output settings and output tasks.
- **User interface settings**.
- **Template management**: projects, collections and tags. The agent finds other templates by name only to read or copy from them.
- **Brand Kit and media assets**: changes to the assets in GraFx Brand Kits or GraFx Media. For kit-wide changes, the agent points you to GraFx Brand Kits.
- **Requests unrelated to templates**.

## Related

- [What you can ask](/GraFx-Genie/design-agent/commands/): example requests per area.
