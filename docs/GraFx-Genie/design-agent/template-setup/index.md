# Prepare your template for the Design Agent

The [Design Agent](/GraFx-Genie/design-agent/) works on any template as is, but it works better with context. It reads the template's structure, not your screen: the better that structure describes itself, the better the agent's work.

## What the agent reads

| In the template | What the agent uses it for |
|---|---|
| **Brand Kit**: colors, fonts, media, paragraph and character styles, components, and their [descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/) | The palette it designs with, instead of invented values. Descriptions say which element fits which purpose. |
| **Layout tree**: names, parent/child structure, sizes, intent (print, digital static, digital animated), the selected layout | Which layout it works on, and which layouts exist. |
| **Frames**: names, type (text, image, shape, barcode, component), position, size, constraints, per-layout anchoring, auto-grow and copyfitting | Finding "the headline", placing new frames, making layouts responsive. |
| **Variables**: names, types, groups, [descriptions](/GraFx-Studio/guides/template-variables/define/#description), image folders and connectors | Reusing what exists, and knowing what a variable is for. |
| **Actions** and their triggers | Explaining and changing logic, and checking which Actions refer to a frame or variable before deleting it. |
| **Media connectors** and **data connectors** in the environment | Linking image variables to a digital asset management (DAM) system, configuring batch output. |
| **Layout presets** of the environment | Adding layouts by preset name ("add an A4 portrait layout"). |
| **Brand Kits**, **templates** and the **component library** of the environment | Proposing or applying a Brand Kit, and copying from a template or library component you name. |
| **Pages**, and **animation** on animated layouts | Managing physical pages, and animating frames. |

The agent also follows your environment's [custom skills](/GraFx-Genie/design-agent/skills/), and answers how-to questions from the GraFx documentation.

## Import a Brand Kit

The Brand Kit is the agent's single source of truth for everything visual: text styles by role, and linked kit colors. Before it designs on a template without a kit, the agent proposes one. See [Brand Kit first](/GraFx-Genie/design-agent/how-it-works/#brand-kit-first).

1. **Create** the Brand Kit in [GraFx Brand Kits](/GraFx-Brand-Kits/guides/create/), with the colors, fonts, media (logos, lifestyle imagery, badges), styles and components the brand uses.
2. **Import** it [in the template](/GraFx-Studio/guides/brandkits/#import-a-brand-kit) from the Brand Kit panel, or ask the agent: "apply the *Spring* Brand Kit". Keep auto-sync on, so kit updates reach the template without re-importing.
3. **Describe** each element: say when to use it. "Primary" is a name; "main brand color, use for headlines and price badge backgrounds" is an instruction. See [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/).

The agent also sees local colors and styles, but only the Brand Kit keeps its choices consistent across templates.

## Name things the way you would say them

The agent finds frames, layouts and variables by name. `Rectangle 12` is hard to refer to; `Price badge` is easy. Rename what you will talk about:

- **Frames**: `Headline`, `Subhead`, `Lifestyle image`, `Logo`, `Legal disclaimer`, `Promo badge`.
- **Layouts**: `A4 portrait`, `Instagram square`, `Digital signage landscape`.
- **Variables**: `Headline`, `Discount badge`, `Lifestyle`. Add a short [description](/GraFx-Studio/guides/template-variables/define/#description) when the name does not say what the variable is for. The agent reads it, and writes one for a new variable whose purpose it knows.

Keep names unique: two frames or Actions with the same name make the agent ask which one you meant.

!!! tip "Let the agent name things"
    "Rename the frames to describe what they contain" is a valid first request on a freshly imported design. Review the result in the Layers panel.

## Structure the layouts

The agent works on the **selected layout**, and in a multi-page document the selected page. Select what you want to change before you ask, or name it: "on the landscape layouts, move the image to the left".

- **Root layout**: keep it as the default layout. Child layouts inherit its size and frames. The agent never deletes the root.
- **[Layout intent](/GraFx-Studio/concepts/layout-intent/)**: set it correctly. The agent applies animation only on digital animated layouts, and bleed only on print layouts. Asked to animate a print or static layout, it asks before it switches the layout to animated.
- **[Layout presets](/GraFx-Studio/guides/layouts/#reference-available-layout-preset-sizes)**: add layouts by name. "Add an Instagram story" uses your environment's preset as it is, with its unit, size, bleed and intent.

## Make frames behave per layout

A design that must work across formats needs [anchoring](/GraFx-Studio/concepts/anchoring/), auto-grow and copyfitting. Set them yourself, or ask the agent to "make this layout responsive":

- It anchors each frame by its role, and sets auto-grow and copyfitting where they fit.
- It tests the layout at three other sizes and fixes what does not hold.
- The layout keeps its size.

Frame [constraints](/GraFx-Studio/concepts/constraints/) (no move, no resize, no inline text edit) limit end users in Run mode, not the agent: asked to move or resize a locked frame, it does, as a Template Designer can. Set them through the chat to keep, for example, the legal disclaimer in place for end users.

## Make components reachable

The agent places components it can reach by name:

- **In the Brand Kit**: a kit component's description tells the agent when and how to use it.
- **Only in the component library**: the agent says so, and places the component after you agree.

To map a component's fields, the agent creates a template variable per field, named after the field, or links a field to an existing variable you name.

## Set up for designing from scratch

To design a complete page from a description, the agent needs a blank template that is nothing but a brand:

1. **Template and kit**: create a new template in GraFx Studio and import the Brand Kit. The kit needs at least a set of colors, a paragraph style for headlines and one for body copy, and the logo as media, all with descriptions.
2. **Root layout**: set it to the size and intent of the first format ("A4 portrait, print"), or let the agent do it: "create a leaflet page, A4 portrait, with 3 mm bleed".
3. **Components**: add the ones the agent should use, such as price tags, promo badges and product cards, to the Brand Kit, with descriptions.
4. **Describe the page**: the agent designs it with the kit's styles, colors, media and logo. The [design from scratch guide](/GraFx-Genie/design-agent/design-from-scratch/) walks through a full example.

## Checklist

Before a longer session with the agent:

- Brand Kit imported, auto-sync on
- Kit colors, media, text styles and components described
- Frames, layouts and variables named as you would say them
- Variables that are not self-explanatory described
- Layout intents correct
- The layout to change selected, and in a multi-page document the page too
- [Custom skills](/GraFx-Genie/design-agent/skills/) for your recurring rules, such as campaign layouts, imagery and naming
