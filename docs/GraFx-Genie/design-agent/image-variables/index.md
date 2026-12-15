# Guide: let end users pick images from a folder

An [image variable](/GraFx-Studio/guides/template-variables/image/) lets end users pick a frame's image from a media connector, such as GraFx Media or your digital asset management (DAM) system. **Limit the picker to one folder** to show only the approved images for that spot.

The [Design Agent](/GraFx-Genie/design-agent/) sets this up in one request.

## Before you start

- **A media connector**: one that holds the images. See [media connectors](/GraFx-Studio/concepts/connectors-media/).
- **The folder**: the one end users may pick from, such as `/Photos/Products`.
- **An image frame**: with a clear name, such as *Product photo*.

## 1. Ask for the image variable

Name the frame, the folder and the image to start with:

> Let end users pick the product photo from the *Products* folder, starting with the white sneaker.

The agent works in this order:

1. **Variable**: an image variable for the frame.
2. **Connector**: your environment's default media connector, or the one you name ("from our DAM"). If none matches, it asks which, with chips.
3. **Folder**: the agent limits the picker to your folder through the connector's folder setting. Without that setting, it says the picker can't be limited.
4. **Default image**: the one you named or the frame's current image, if that image is in the variable's connector. Otherwise none, and the agent says so. The frame stays empty until an end user picks one.
5. **Link**: the agent links the variable to the frame. The frame keeps its size and position.

The reply sums up the result in one sentence.

A new image frame holds a fixed image unless you say end users pick it: "add a product photo that users can change".

## 2. Make the folder follow another variable

When the folder depends on an end-user choice, such as a brand, ask:

> Make the product photo's folder follow the *Brand* list.

The other variable's value becomes the **whole folder path**. For a fixed part plus a changing part, the agent offers a list variable of full paths, such as `/Products/Cola`, with display names, such as *Cola*.

An image variable or a group can't be the folder's source.

## 3. Leave the whole library open

> Add an image that changes per product.

With no folder named, the picker opens the connector's whole library, and the agent says so.

## How the image fills its frame

The agent picks the fit mode by the kind of image:

- **Smart Crop**: lifestyle photos.
- **Fit**: product shots, logos and illustrations.
- **Fill**: backgrounds.

It reads the kind from the asset's name and folder, so name folders by kind, such as *Lifestyle* or *Products*. To use another fit mode, ask for it.

!!! warning "No images from a web address"
    The agent places images from the Brand Kit or a media connector only. Add the image to GraFx Media or your DAM first.

## Check it in Run mode

In **Run** mode, open the image variable in the form. Check that the picker opens on the right folder and shows the default image.

## Related

- [How to work with image variables](/GraFx-Studio/guides/template-variables/image/#connector-settings): the same settings by hand.
- [Media connectors: narrowing down the selection](/GraFx-Studio/concepts/connectors-media/#narrowing-down-the-selection).
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/): describe media so the agent picks the right image.
