# Guide: let end users pick images from a folder

An image that end users may change is an [image variable](/GraFx-Studio/guides/template-variables/image/) linked to the image frame. End users pick the image from a media connector, such as GraFx Media or your DAM. Limit the picker to one folder, and they only see the approved images for that spot. The [Design Agent](/GraFx-Genie/design-agent/) sets up the variable, the connector, the folder and the default image in one request.

## Before you start

- **A media connector in your environment** that holds the images. The agent uses the environment's default media connector unless you name another. See [media connectors](/GraFx-Studio/concepts/connectors-media/).
- **The folder** that holds the images end users may pick from, such as `/Photos/Products`.
- **An image frame** in the template, with a name you can use, such as *Product photo*.

## 1. Ask for the image variable

Name the frame, the folder, and the image to start with:

> Let end users pick the product photo from the *Products* folder, starting with the white sneaker.

The agent works through it in this order:

1. **The variable.** It creates an image variable for the frame.
2. **The connector.** It uses your environment's default media connector, or the one you name ("from our DAM", "from Bynder"). When none matches the name you used, it asks which, with the media connectors as chips.
3. **The folder.** It limits the picker to the folder you named, through the connector's own folder setting. When the connector has no such setting, the agent says the picker can't be limited.
4. **The default image.** The image you named, or the image already in the frame when that image is in the variable's connector. When nothing tells, the agent sets none and says so: the frame stays empty until an end user picks an image.
5. **The link.** It links the variable to the frame. The frame keeps its size and position.

The reply says, in one sentence, which frame and variable it set up, with the connector, the folder and the default image.

A new image frame you ask for is a fixed image unless you say end users pick it: "add a product photo that users can change".

## 2. Make the folder follow another variable

When the folder depends on a choice end users make, such as a brand, ask for that:

> Make the product photo's folder follow the *Brand* list.

The folder setting then takes its value from the other variable. That variable's value is used as the whole folder path, so for a fixed part plus a changing part, the agent offers a list variable whose values are the full paths, such as `/Products/Cola`, with display names end users see, such as *Cola*. An image variable or a group can't be the source of a folder.

## 3. Leave the whole library open

> Add an image that changes per product.

With no folder named, the picker opens the whole library of the connector, and the agent says so.

## How the image fills its frame

The agent sets the frame's fit mode by the kind of image: Smart Crop for a lifestyle photo, Fit for a product shot, logo or illustration, Fill for a background. It tells the kind from the asset's name and folder. Name your folders by kind, such as *Lifestyle* or *Products*, and the fit mode follows. To use another fit mode, ask for it.

The agent places images from the Brand Kit or a media connector only, not from a web address. Add the image to GraFx Media or your DAM first.

## Check it in Run mode

Switch to **Run** mode, open the image variable in the form, and check that the picker opens on the right folder and shows the default image.

## Related

- [How to work with image variables](/GraFx-Studio/guides/template-variables/image/#connector-settings): the same settings by hand.
- [Media connectors: narrowing down the selection](/GraFx-Studio/concepts/connectors-media/#narrowing-down-the-selection).
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/): name and describe media so the agent picks the right image.
