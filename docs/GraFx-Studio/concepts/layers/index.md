# Layers

A layer groups frames so you can stack, lock, show and hide them together. A logo layer, a legal-text layer or a regional-offer layer can each be switched on or off per layout, or by a condition on a variable, and can be kept out of the output.

## How layers work

- Every frame belongs to exactly one layer.
- A document always has at least one layer. Layers can't be nested.
- The document has one set of layers, shared by every layout and every page.
- Everything on a higher layer appears above everything on a lower layer. The frames of a layer always stay together in the stacking order, also when you add, paste, duplicate or reorder frames.
- The [Layers panel](/GraFx-Studio/overview/timeline/) lists the top layer first, with its frames nested underneath.

A template made before layers existed opens with one layer, **Layer 1**, that holds all its frames in their original order.

### Names

A new layer is added on top and named **Layer N**, with the first free number. Layer names can't be empty and must be unique, ignoring case. A duplicated layer gets a number added, such as *Logo 1* for a copy of *Logo*.

### Active layer

There is always one active layer. New frames are created on the active layer.

- Selecting a layer makes it active and selects all its frames on the current page.
- Selecting frames on one layer makes that layer active.
- When a document opens, the top layer is active.

Copied and duplicated frames land on the layer of the source frame, directly above it. Cut frames are pasted on the active layer.

## Locked layers

Locking a layer protects its frames on the canvas. The lock applies to the whole document, on every layout.

Frames on a locked layer can't be clicked, moved, resized, rotated or edited on the canvas, and aren't part of **Select all**. You can still select them in the Layers panel.

When a selection mixes frames on locked and unlocked layers, one bounding box surrounds all of them. Moving, rotating and resizing change only the frames on unlocked layers. Delete, cut and duplicate apply to every selected frame.

## Visibility per layout

Each layout sets the visibility of each layer:

- **Visible**
- **Hidden**
- **Conditional**: the layer shows when its conditions are met.

A frame shows when the frame itself is visible and its layer is visible on the selected layout.

### Conditions

A conditional layer can have one or more conditions on variable values. **All conditions must be met** for the layer to show. Add them with **Edit visibility condition** in the layer properties.

For a Short text, Long text or List variable, a condition uses **Contains**: it checks whether the variable contains a value, ignoring case and leading or trailing spaces. An empty or missing value fails the condition.

![The Visibility conditions dialog with one condition: Variable, Headline, Contains, recover](layer-conditions.png){.screenshot-full}

The editor evaluates conditions with the current variable values. For data-driven output, conditions are evaluated for each record.

### Layout inheritance

A [child layout](/GraFx-Studio/concepts/layouts/) inherits the layer settings of its parent. When you change a setting of a layer on a child layout, that layer's settings are overridden as a whole on that layout. Resetting the layout's overrides resets its layer settings too.

## Include in output

Per layout, each layer has an **Include in output** setting:

![The Include in output list open on Same as visibility, Not included and Always included](include-output.png){.screenshot}

| Setting | Effect |
|---|---|
| **Same as visibility** (default) | The layer is in the output when it is visible |
| **Not included** | The layer is never in the output, even when visible in the editor |
| **Always included** | In PDF output with optional content groups, the layer is always written, also when hidden |

Use **Not included** for guides, notes or placeholders that help in the editor but don't belong in the result.

Leaving a layer out doesn't move other frames or reflow text, so the space it took stays empty.

### Image, video and HTML output

PNG, JPG, GIF, MP4 and HTML output is always flat. It contains the visible layers, minus those set to **Not included**.

### PDF layers

The PDF output setting [Output layers as optional content groups](/GraFx-Studio/guides/output/settings/#output-layers-as-optional-content-groups) is on by default. Each included layer becomes a named layer in the PDF, top layer first:

- A visible layer starts switched on in the PDF.
- A hidden layer set to **Always included** is in the PDF, switched off.
- **Not included** layers, and layers hidden by a condition, are left out.

With the setting off, or with PDF 1.4 output, the PDF is flat and contains only the layers that are visible and included.

## Layers in the SDK

Integrations can create, duplicate, rename, reorder, lock, select and delete layers, move frames between layers and set layer properties per layout. See the [LayerController](https://chili-publish.github.io/studio-sdk/classes/controllers_LayerController.LayerController.html) in the Studio SDK reference.

[All feature videos](https://www.youtube.com/playlist?list=PLLHtQ1R6R-B_m7XAVySM9OjbbUscsgBOH)
