# Frames & Timeline

The Layers panel shows the [layers](/GraFx-Studio/concepts/layers/) of the document, top layer first, with the frames of each layer nested underneath. For animated layouts, it also shows the timeline of each frame.

![The Layers panel with the layers Legal, Logos, Player tag, Headline, Photos and Background, the frames of Logos and Headline nested underneath, and Background locked](layers-panel.png){.screenshot-full}

## Work with layers

- **Add a layer**: click **+** at the top of the panel. The new layer is added on top, selected, and its properties open in the right panel.
- **Lock a layer**: click the lock icon on the layer row. See [Locked layers](/GraFx-Studio/concepts/layers/#locked-layers).
- **Show or hide a layer**: click the eye icon on the layer row and choose visible, hidden or conditional. See [Visibility per layout](/GraFx-Studio/concepts/layers/#visibility-per-layout).

![The visibility menu of a layer, with icons for visible, hidden and conditional](visibility-menu.png){.screenshot}

The **…** menu of a layer has **Send backward**, **Send to back**, **Bring to front**, **Bring forward**, **Rename**, **Delete**, **Duplicate** and **Lock**. Deleting a layer deletes its frames on every page and layout, after confirmation. The last layer of a document can't be deleted.

![The menu of the Player tag layer, from Send backward to Lock](layer-menu.png){.screenshot}

### Move frames to a new layer

Select the frames, open the **…** menu of a frame and choose **Add to new layer**. Frames can also be dragged from one layer to another.

![The menu of the Volt Logo frame, with Add to new layer highlighted](frame-menu.png){.screenshot}

New frames are created on the [active layer](/GraFx-Studio/concepts/layers/#active-layer).

## Layer properties

With a layer selected, the right panel shows its properties for the selected layout:

- **Include in output**. See [Include in output](/GraFx-Studio/concepts/layers/#include-in-output).
- **Visibility**: the number of conditions, and **Edit visibility condition** to add or change them. See [Conditions](/GraFx-Studio/concepts/layers/#conditions).

![The properties of a layer: Include in output set to Same as visibility, and 1 visibility condition added](layer-properties.png){.screenshot}

With one frame selected, the right panel shows that frame's properties. With several frames selected, select a single frame to see and edit its properties.
