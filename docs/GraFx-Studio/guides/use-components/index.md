# Use components in a template

This guide explains how to place components on a template canvas, configure how they fill their frame, and map their variables to template variables.

See [Components](/GraFx-Studio/concepts/components/) for an introduction, or [Build a component](/GraFx-Studio/guides/build-component/) to create one first. New to components? Start with the [tutorial](/GraFx-Studio/guides/components-tutorial/) for a full end-to-end walkthrough.

!!! warning "HTML output not supported"
    Templates that include components cannot be exported as HTML. Print, static digital, and animated digital (GIF, MP4) output are all supported.

## Place a component

Open the template in the Template Designer Workspace. In the left toolbar, click the **Resources** icon at the bottom.

The Resources panel opens. Select **Components**.

![Resources icon in the left toolbar of the template workspace](resources-icon.png){.screenshot}

The component browser opens, showing all available components. Use the search field to find a component by name.

![Component browser with search results showing Component-Price](component-browser-search.png){.screenshot}

Click a component to place it on the canvas. The component is placed as a frame at the center of the active layout.

> **Placement rules:** The component is placed at the center of the canvas. If the component's default size is larger than the current layout, it is scaled down to fit within the layout boundaries.

### Place a component from the Brand Kit

When the template's [Brand Kit](/GraFx-Studio/guides/brandkits/) contains components, they are also available in the **Components** tab of the Brand Kit panel. This keeps the brand's approved design elements — a price tag, a promo badge — next to its colors, styles and media.

Click a component in the Components tab to place it. It is placed exactly like a component from the Resources panel, with the same placement rules. To add more components to the Brand Kit, click **+** at the top right of the tab and pick them from the environment's component library.

![Opening the Brand Kit from the Resources panel, switching to the Components tab and placing a product price component on the canvas](ComponentBrandKits.gif){.screenshot-full}

The component frame points to the component itself, not to the Brand Kit:

- Removing a component from the Brand Kit does not affect frames already placed in the template.
- Editing or deleting the component behaves the same as for a component placed from Resources.

The Components tab is not available in the Component Workspace.

## Multiple instances

You can place the same component multiple times on the same page. Each placement is an independent instance with its own position, size, and variable mapping.

![Two instances of the same pricing component placed on a template canvas](scenario-2-canvas.png){.screenshot-full}

This is the basis for use cases like a coupon sheet (same pricing component, once per coupon) or a leaflet page (same product ad component, once per product).

## Resize Mode

A component can have multiple layouts — for example a square, horizontal, and vertical version of the same design. The **Resize Mode** setting controls how the component fills the frame you've placed it in.

With a component frame selected, find the **Resize Mode** section in the right properties panel.

![Resize Mode dropdown in the properties panel with three options](resize-mode-dropdown.png){.screenshot-full}

In short: **Scale** fits the component inside the frame. **Resize** gives the component the frame's dimensions and lets it adapt internally. **Scale and resize** does both — scale first, then resize to fill what's left. **Scale** is the default.

Resize Mode is an inheritable property: when a layout overrides it, the dropdown is marked in the usual warning color, and the override can be reset like any other inherited setting.

### Scale

The component is scaled to fit inside the frame, preserving its aspect ratio. Everything inside scales with it — including the real-world size of text. Any space the component doesn't cover appears as white space.

Use Scale when you want the design to look the same, just bigger or smaller — for example resizing an A4 layout to A5.

### Resize

The frame's width and height become the component's dimensions. The component adapts internally using anchoring, copyfitting, autogrow, and actions — but absolute sizes such as font size stay the same.

Use Resize when a component must occupy different frame sizes while keeping its text consistent — for example, a promo block that spans one or two slots on a leaflet without the font getting bigger.

### Scale and resize

The component is scaled to fit, then — if its aspect ratio doesn't match the frame — its width or height is extended so it fills the frame. Internal rules handle that extension, so nothing overflows.

Use Scale and resize when you want the component to fill the frame without leaving white space and without text getting bigger.

### Switching layouts via an action

Resize Mode controls how the component fits the frame, but not which internal layout is active. Layout switching is not part of any Resize Mode — it happens only when an action inside the component calls `selectLayout`. The mechanism below works the same way in all three modes, though it's most useful with **Scale**, where aspect ratio is preserved and picking the right layout prevents unnecessary white space.

When the frame is resized in the template, a **Page size changed** event fires inside the component, regardless of which Resize Mode is selected. Use that event together with **Document loaded** (for the initial open) to run a script that picks a layout.

The example below chooses between a vertical and horizontal layout based on aspect ratio. A component is a self-contained page in its own right, so inside the action `getPageWidth()` and `getPageHeight()` give you the component's current page dimensions, and `selectLayout` swaps the active layout.

Open the component, add a new action, and on the **Triggers** tab add both **Document loaded** and **Page size changed**.

![Triggers tab with Document loaded and Page size changed selected](triggers.png){.screenshot-full}

On the **Action** tab, paste the script below. It reads the page dimensions and calls `selectLayout` with the name of the layout to switch to. Replace `"vertical"` and `"horizontal"` with the names of the layouts you've defined — and feel free to extend the logic for more than two layouts.

![Action tab with the aspect-ratio script](action.png){.screenshot-full}

Script to place inside the component:

```javascript
/* Based on the aspect ratio of the page, select one layout or the other.
   For a taller aspect ratio, select the vertical layout; otherwise the horizontal one. */
const pageWidth = getPageWidth();
const pageHeight = getPageHeight();
const aspectRatio = pageHeight / pageWidth;

if (aspectRatio > 1) {
  selectLayout("vertical");
} else {
  selectLayout("horizontal");
}
```

## Variable mapping

Variable mapping is how you connect the component's variables to variables at the template level. This is what allows each component instance to show different data — even when it's the same component placed multiple times on the same page.

### Open the mapping modal

Select a component frame on the canvas. In the right properties panel, find the **Component Variables** section and click **Manage mapping**.

The **Map component elements to variables** modal opens.

![Map component elements to variables modal with Not mapped and Mapped tabs](mapping-modal.png){.screenshot-full}

### The mapping modal

The modal has two tabs:

- **Not mapped** — component variables that are not yet connected to a template variable
- **Mapped** — component variables that have already been connected

![Unmapped Component Variables](unmapped.png){.screenshot}

![Mapped Component Variables](mapped.png){.screenshot}

Each row shows:

- **Component element** — the variable defined in the component, with its type icon
- **Map to** — how the connection is made: to a new variable, an existing one, or a data source column
- **Variable** — the template variable that will receive or supply the value

### Map to a new variable

If the template does not yet have matching variables, set **Map to** to **New variable**. GraFx Studio creates a new template variable for each component variable, named automatically based on the component variable name.

The summary at the bottom of the modal shows how many mappings will be created and how many new variables will be added. Click **Apply** to confirm.

A new variable takes over the [description](/GraFx-Studio/guides/template-variables/define/#description) of the component variable. Two types get a new variable of a different type:

- **Rich text** gets a **Multi-line text** variable. See [Rich text variables in components](/GraFx-Studio/guides/template-variables/rich-text/#rich-text-variables-in-components).
- **Image** gets a **Single-line text** variable that holds the asset ID. To let end users browse for an image, create an **Image** variable first and [map to it](#map-to-an-existing-variable).

![Mapping modal showing two component variables mapped to new variables](newvarmapping.png){.screenshot-full}

### Map to an existing variable

If the template already has variables — for example because another instance of the same component was already mapped — set **Map to** to **Variable** and choose the existing template variable from the dropdown.

This is also how you connect two component instances to the **same** template variable, if you want them to always show the same value.

The dropdown lists the template variables with a compatible type. The types don't have to be the same: a **Single-line text** component variable, for example, can also be mapped to a list, number or date variable. See [Type compatibility](/GraFx-Studio/concepts/component-mapping/#type-compatibility) for all combinations.

Component **image** variables map to an **Image** variable that uses the same connector, or to a **Single-line text** or **Single-select list** variable that holds the asset ID. See [Passing an image into a component](/GraFx-Studio/guides/build-component/#passing-an-image-into-a-component).

![Mapping modal with a text element set to Variable, and the dropdown listing list, text, number and date variables, each with its type icon](existingvarmapping.png){.screenshot-full}

### Map to a data source column

Set **Map to** to **Data source column** to connect the component variable directly to a column of a [Data source variable](/GraFx-Studio/guides/template-variables/data-source/) — pick the Data source variable, then one of its columns.

This is the fastest way to fill a whole component from a single record: the end user selects one row, and every mapped element of the component updates at once. A product card can take its name, price, and image from the record that was picked.

Column types are checked the same way variable types are: a number variable maps only to a numeric column, a date variable only to a date column. Component **image** variables map to a text column, which holds the image reference.

!!! note "Components cannot own a Data source variable"
    **Data source** is not available as a variable type inside the component editor. A component gets record data through mapping from the template that places it, which keeps the component reusable across templates that use different data sources.

### Hide a component variable from mapping

Not every variable in a component is meant to be mapped — an intermediate value assembled by an action, or a flag driving a visibility condition, only clutters the mapping list.

In a component variable's general settings, the **Available for mapping** toggle controls this. It is on by default, so existing components are unaffected. Switch it off and the variable no longer appears in the parent template's mapping list; any mapping configured earlier is no longer applied.

### Per-instance mapping

Each component instance on the canvas has its own mapping configuration. A template with three price tag components on one page can map each to a completely different set of template variables — `price_1`, `price_2`, `price_3` — so each coupon shows its own price independently.

### Mapped variables in the variable list

After applying the mapping, the new template variables appear in the variable list under a **Component** group, named after the component instance.

These variables work like any other template variable — they can be used in actions, exposed in Studio UI, or driven by a data source.

## User constraints on a component frame

A component frame supports the same **user constraints** as other frame types, controlling how end users can manipulate the frame itself in Studio UI:

- **Allow horizontal move**
- **Allow vertical move**
- **Allow rotation**
- **Allow resize**, with **Constrain proportions**

All options are disabled by default. Enabling resize or rotation also enables horizontal and vertical movement. See [Constraints](/GraFx-Studio/concepts/constraints/).

<video width="690" autoplay="true" loop="true" muted="true">
  <source src="component-frame-user-constraints.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>

These constraints govern the frame on the canvas. They are unrelated to the variable range checks described below.

## Constraint compatibility

When you map a component variable to an existing template variable, GraFx Studio checks whether the two variables are compatible. If the component variable has a range constraint (e.g. a number variable restricted to `[-10, -5]`) and the template variable has an overlapping or incompatible range (e.g. `[0, 10]`), the mapping row shows an **error state** and the mapping cannot be applied until the ranges are made consistent — either by updating the component variable or the template variable.

!!! warning "Required variables are not inherited"
    If a component variable is marked as **required**, mapping it to a template variable does **not** automatically make the template variable required. There is no visual indicator in Run Mode or Studio UI that a mapped template variable feeds into a required component variable. If output is generated while the value is empty, the output will fail. Check the error report on the output task page for details.

## Reset a mapping

To remove all mappings for a component instance, open **Manage mapping** and click **Reset**. This clears all connections without deleting the template variables that were created.
