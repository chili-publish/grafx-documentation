# Capabilities

This page lists, per area of GraFx Studio, what the [Design Agent](/GraFx-Genie/design-agent/) can do. It is a high-level overview, not a complete reference. For example requests per area, see [What you can ask](/GraFx-Genie/design-agent/commands/).

- **Supported:** the agent can read and change it. The note says how it goes about it, where that matters.
- **Not supported:** the agent can't do it, for the reason in the note. Ask for it, and the agent tells you it is out of reach; make that change by hand in GraFx Studio.

## Working with the Design Agent

| Feature | Status | Notes |
| --- | --- | --- |
| Explain a template | Supported | Its variables and where each is used, its layouts and its Actions, in plain words. |
| Answer how-to questions | Supported | From the GraFx documentation, with a link to the page it used. A question doesn't change the template. |
| Undo a change | Supported | Each change the agent makes is one undo step, so a request with several changes can take several undos. |
| Replies in your language | Supported | The agent replies in the language of your message. |

See [How the Design Agent works](/GraFx-Genie/design-agent/how-it-works/).

## Layouts and pages

| Feature | Status | Notes |
| --- | --- | --- |
| Create, duplicate and delete layouts | Supported | A new layout goes beside the selected one. For variants, the agent asks whether they should be child layouts or separate ones. |
| Duplicate or move a layout under another parent | Not supported | GraFx Studio keeps a duplicate under the same parent, and moves layouts only within one parent. |
| Layout name, display name, size and intent | Supported | Including your environment's layout presets, such as "Instagram story" or "A4", and hiding a layout from end users. |
| Bleed | Supported | In a new print design, art that touches an edge runs into the bleed. On a digital layout, the agent offers to switch to print. |
| End-user resizable layouts | Supported | Without limits from you, end users can resize from 50% to 200% of the width, with the ratio locked. |
| Inherited and overridden layout settings | Supported | The agent reads which settings a child layout overrides, and can change them. |
| Inherited and overridden frame properties per layout | Supported | Position, size, visibility, anchoring, auto-grow and copyfitting can differ per layout. |
| Layout fill color | Supported | |
| Layout private data | Not supported | Private data belongs to integrations. |
| Pages: add, remove, duplicate, reorder, show and hide | Supported | On a print layout. With a digital layout selected, the agent changes no pages and offers to select a print layout. |
| Multi-page documents | Supported | The agent works on the selected page, asks which page when that isn't clear, and asks before it resizes a layout, because every page changes. |
| Move or copy a frame to other pages | Supported | A moved frame keeps its content, styling, name and end-user permissions. |
| Copy layout settings to other layouts | Supported | The agent says what was copied and what wasn't. |

## Frames

| Feature | Status | Notes |
| --- | --- | --- |
| Text frames | Supported | New text gets one of the template's paragraph styles, picked by its role. |
| Image frames | Supported | The fit mode follows the kind of image: Smart Crop for a lifestyle photo, Fit for a product shot, logo or illustration, Fill for a background. |
| Images from a web address | Not supported | For security, the agent places images only from the Brand Kit or a media connector. |
| Shape frames | Supported | Rectangles, ellipses, polygons with 3 to 20 sides, and custom shapes. |
| Barcode frames | Supported | Including QR codes, with a value end users can change through a variable. |
| Component frames | Supported | See [Components](#components). |
| Move, resize and rotate frames | Supported | |
| Duplicate and delete frames | Supported | The agent asks first when a delete would break an Action or remove every frame. |
| "This frame" and the selection | Supported | With one frame selected, "this frame" means that frame; otherwise the agent asks which one. |
| Fill, stroke, corner radius and opacity | Supported | Colors come from the Brand Kit unless you name another. |
| Gradients | Supported | Linear gradients, from the Brand Kit or made from two kit colors. |
| Drop shadows | Supported | |
| Clip an image to a shape | Supported | |
| Stacking order | Supported | |
| Show and hide frames per layout | Supported | |
| Anchoring, auto-grow and copyfitting | Supported | |
| Make a whole design responsive | Supported | The agent anchors every frame by its role, then tries the layout at three other sizes. The layout keeps its size. |
| Manual image crop | Not supported | GraFx Studio crops only by hand, so the agent uses Fit, Fill or Smart Crop. |
| Rename frames | Supported | Actions that use the old name are updated. The agent asks first when you rename several things at once. |

## Text

| Feature | Status | Notes |
| --- | --- | --- |
| Write and format text | Supported | A change to the words, size, font, color, alignment or line height keeps each paragraph's style. |
| Insert a variable into text | Supported | |
| Fix text that overflows its frame | Supported | |
| Text that differs per layout | Not supported | GraFx Studio uses the same text and styles on every layout, so the agent offers a copy of the frame for that layout. |

## Variables

| Feature | Status | Notes |
| --- | --- | --- |
| Single-line and multi-line text variables | Supported | |
| Make text or an image editable | Supported | The agent creates a variable that holds the current text or image; the frame keeps its style. |
| Image variable | Supported | On the environment's default media connector, such as GraFx Media or a connected DAM, unless you name another. |
| Image variable: limit to a folder | Supported | When the media connector supports folders. The folder can follow another variable's value. See [Guide: let end users pick images from a folder](/GraFx-Genie/design-agent/image-variables/). |
| Image variable: default image | Supported | From your request, or the frame's current image. With neither, the frame stays empty until an end user picks one. |
| Image variable: upload and browse settings | Supported | |
| Single-select list variable | Supported | The display names of list items are kept. |
| Boolean variable | Supported | |
| Number variable | Supported | Including minimum, maximum, decimals, stepper and separators. |
| Date variable | Supported | Including display format, date range and excluded days. |
| Variable groups | Supported | |
| Variable properties | Supported | Required, read-only, label, help text, placeholder, prefix and suffix. |
| Variable descriptions | Supported | A new variable gets a short description when the agent knows what it is for. |
| Display names for variables and list items | Supported | |
| Rename variables and variable groups | Supported | The agent asks first when Actions, display names or data source columns use the name. |
| Merge and duplicate variables | Supported | Merging updates the Actions that read the old variables. |
| Variable visibility conditions | Supported | Show a variable on all layouts or some, or only when other variables have given values. |
| Variable private data | Not supported | Private data belongs to integrations. |

## Actions

| Feature | Status | Notes |
| --- | --- | --- |
| Create, change and delete Actions | Supported | The agent checks that every frame, variable and layout an Action names exists. |
| See which Actions changed | Supported | The chat lists the Actions a request added, changed or deleted under the reply. |
| Show and hide frames with a toggle or a list | Supported | Actions run only in Run mode, so the agent also sets the canvas to what the Action shows for the current values. |
| Check which Actions refer to a frame or variable | Supported | Before a delete or rename that would break an Action, the agent asks what to do. |
| Merge Actions | Supported | The merged Action keeps every trigger. |
| Rename Actions | Supported | |
| Switch a Brand Kit theme from an Action | Supported | |

## Brand Kit

| Feature | Status | Notes |
| --- | --- | --- |
| Use the Brand Kit by default | Supported | New text gets a paragraph style by its role, and fills and strokes use linked kit colors. |
| Colors | Supported | Including descriptions. Before it adds, changes or deletes a template color, the agent asks. |
| Spot and Pantone colors | Supported | The agent uses the template's color with that name, and asks you to add it in GraFx Brand Kits if there isn't one. |
| Fonts | Supported | Through paragraph and character styles, or by name on top of a style. |
| Media | Supported | Including descriptions. The agent uses an image only when what it shows suits the design. |
| Paragraph and character styles | Supported | Including descriptions. Before it adds, changes or deletes a style, the agent asks. |
| Components | Supported | Including descriptions. A component that is only in the library is placed after you confirm. |
| Themes | Supported | Switch to a theme by its name. |
| Apply a Brand Kit | Supported | One of your environment's kits, by name. The agent asks first when the template already has one. |
| Propose a Brand Kit | Supported | On a template without a Brand Kit, the agent proposes the kit that fits your request, and applies it when you agree. |

## Components

| Feature | Status | Notes |
| --- | --- | --- |
| Place a component | Supported | From the Brand Kit first; a component that is only in the library is placed after you confirm. |
| Map component variables to template variables | Supported | The agent creates a template variable per field, grouped per component, or links a field to an existing variable you name. |
| Edit a component in the component workspace | Supported | Before a change that could break the templates that use the component, the agent asks. |
| Layout switching in a component | Supported | For a component with layouts of different shapes, the agent offers an Action that switches to the best-fitting layout. |
| "Available for mapping" | Supported | |
| Reach inside a component frame from an Action | Not supported | An Action reaches only the template variables linked to the component's fields. |
| Pages, nested components, data sources, list variables, animation, bleed, private data, user interface settings, frame constraints, end-user resizing, variable visibility conditions and output in a component | Not supported | A component can't hold these; the template that places it sets them. |

## Animation

| Feature | Status | Notes |
| --- | --- | --- |
| Animate a layout | Supported | Only animated layouts animate. The agent asks before it switches a print or static layout, and switches no layout in a multi-page document. |
| Change part of an animation | Supported | Only what you name changes. The agent asks before it lengthens the timeline. |
| Copy an animation from another template | Supported | |

## Data and output

| Feature | Status | Notes |
| --- | --- | --- |
| Data source and data connectors | Supported | One of your environment's data connectors. The agent asks for its settings, such as a Google Sheet's address. See [Guide: set up batch output](/GraFx-Genie/design-agent/data-source/). |
| Match data source columns to variables | Supported | A variable that nearly matches a column takes the column's name and keeps its old name as its label. The agent asks before it creates variables for other columns. |
| Create a data connector or its credentials | Not supported | Admins set up connectors and their sign-in in CHILI GraFx. |

## Design

| Feature | Status | Notes |
| --- | --- | --- |
| Generate a design from a prompt | Supported | With the Brand Kit's styles, colors and logo, adding no new colors or styles. Print or screen follows from the piece. |
| Folded and two-sided pieces | Supported | A tri-fold or bi-fold gets equal panels, and a front and back become two pages. |
| Adapt a design to another format | Supported | After it makes layouts at other sizes, the agent checks the two most at risk and offers to rework any that break. |
| Redesign or rebalance a design | Supported | The agent keeps your photos, variables and copy, and hides frames the new design doesn't use instead of deleting them. |
| Check a design visually | Supported | |
| Text contrast check | Supported | When text reads below 3:1 on what is behind it, the agent recolors it if it chose the color, or offers a fix if you did. |
| Empty photo frames | Supported | A photo the Brand Kit can't supply gets an empty, named image frame for you to fill. |
| Placeholder facts | Supported | Unless you give them, names, addresses, phone numbers, prices and dates get obvious placeholders. |
| Copy from another template or library component | Supported | Variables, layouts, frames, animations and Actions, from one other template or component per request. See [Guide: copy from another template](/GraFx-Genie/design-agent/copy-from-template/). |
| End-user editing constraints | Supported | Text that a variable fills is changed in the form, not on the canvas. |

## Custom skills

| Feature | Status | Notes |
| --- | --- | --- |
| Custom skills | Supported | The agent applies each skill whose description fits the request, up to 40,000 characters of skill instructions in total. See [custom skills](/GraFx-Genie/design-agent/skills/). |
| Export and import skills between environments | Supported | See [Manage skills](/CHILI-GraFx/guides/manage-skills/#export-and-import-skills). |
| Check custom skills for conflicts | Not supported | |

## Administration

| Feature | Status | Notes |
| --- | --- | --- |
| Opt out per environment | Supported | See [Availability and usage](/GraFx-Genie/design-agent/manage/). |
| Usage report | Not supported | Your Account Manager can tell you where you stand. |

## Outside the Design Agent's scope

The Design Agent works on the open template. By design, it does not handle:

- generating output, output settings and output tasks;
- user interface settings;
- template management: projects, collections and tags. The agent finds other templates by name only to read or copy from them;
- changing the assets in GraFx Brand Kits or GraFx Media. For kit-wide changes, it points you to GraFx Brand Kits;
- requests unrelated to templates.
