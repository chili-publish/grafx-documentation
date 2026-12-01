# Layouts templates

A Layouts template links a GraFx Publisher template to GraFx Experience, so users can create documents from it in the browser. For each template, you set who can use it, how the editor looks, how documents move between users, and how they can be exported.

!!! warning "Existing templates only"
    Layouts is a legacy extension. Build new templates in GraFx Studio and add them with the [CHILI GraFx extension](/GraFx-Experience/concepts/chili-grafx-extension/).

## Who builds the templates

Templates are built in GraFx Publisher from your existing designs and prepared for automation. Building them takes training in GraFx Publisher, so a service partner often builds them, and also configures them in Layouts so the whole setup is tested before users get access. CHILI publish can recommend a service partner.

Your license sets how many templates can be **active** at the same time.

## Add a template

You can add a template without a GraFx Publisher license of your own. You need the template's document ID from whoever built it.

1. Open **Admin Console** > **Extensions** > **Installed** > **Layouts** > **Templates**.
2. Click **New template**.
3. Fill in the form:

    | Field | Description |
    |---|---|
    | **Name** | The name admins see. It can differ from the name in GraFx Publisher |
    | **Title** | The name users see |
    | **Reference** | A unique internal reference |
    | **CHILI document ID** | The ID of the template in GraFx Publisher |

4. Click **Create** to open the template's configuration.

## General settings

Make the template active or inactive, change the details you entered, and optionally choose a **category**, add **notes**, and upload a **preview image**.

## Workflow settings

### User groups

You can set a different workflow per user group. Templates are placed on pages, so the user groups that can open the page must also have access to the template's workflow. Otherwise users see an empty page when they try to create a document.

### Editor settings

After selecting the user groups, assign the **CHILI editor settings** that control how the editor looks for this template. Each kind of template usually has its own editor setting. The wrong one can hide controls, or show options users shouldn't change.

Editor settings link a **GraFx Publisher workspace** to Layouts. A workspace defines the look of the document editor and guides users through the steps to create a document. One workspace can serve several similar templates, or you can create one per template.

Create the editor setting before you assign it:

1. Open **Admin Console** > **Extensions** > **Installed** > **Layouts** > **CHILI editor settings**.
2. Click **New editor setting**.
3. Enter a **name** and the workspace details from GraFx Publisher. If a service partner built your templates, they provide these values.

### Collaboration settings

Two users can't edit a document at the same time, but a user can **transfer** a document to another user. The collaboration settings decide who appears in the list of people a document can be transferred to.

Add one or more user groups. Users in those groups can transfer documents to each other. **All users** shows everyone in the portal, which is usually too broad. Narrow the list with:

| Option | Who appears in the list |
|---|---|
| **Exact crossmatch** | Only users in exactly the same user groups as the current user |
| **Only show users that appear in the same user groups as the currently logged-in user** | Users who share at least one of the selected groups with the current user |

To let users transfer documents, turn on **Show editor column** in the settings of the page where the template is placed.

A typical flow: a user adds text and images, transfers the document to a copywriter to review the text, then to a designer to check the images, and then requests approval before download or print.

### Approval settings

When an export profile has **Document approval required** turned on, it can only be used once the document is approved. Select the user group of the approvers. They receive an email when someone requests approval, and can start the approval.

## Export options

Choose which [export profiles](/GraFx-Publisher/layouts/exports/#export-settings) users can use with this template: PDF, image, or an order to a [print partner](/GraFx-Publisher/layouts/print-partners/). Each export option can be limited to specific user groups.

## Extra features

Depending on how the template was built, these options are available.

### Variable-driven templates

In a variable-driven template, the editable content is stored as **variables** in the database instead of in the document itself.

| Advantages | Disadvantages |
|---|---|
| Users can create documents while the template is still being developed | Only variables can be edited, not the content inline |
| When the template changes, documents update without losing content | After a template update, documents on the older version can't be edited, exported, or duplicated until they are updated |
| Users always work with the latest template version | Less flexible than fully editable templates |
| Users can switch to another template with similar variables, for example to make the same content in another format | |

After you change a variable-driven template in GraFx Publisher, publish a new template version from the Admin Console. Documents with these statuses are not affected by a new version: **Approval requested**, **Approved**, **Waiting for order approval**, **Locked**, and **Archived**.

### Metadata source

On portals with the Assets extension, map template frames to **metadata attributes** of assets. When a user places an image, its metadata, such as product information, price, or availability, is filled into the document.

1. Click **Import CHILI fields** to load the frames that have metadata attributes.
2. Click **Import metadata fields** to load the metadata attributes.
3. Link each frame field to its metadata attribute.

### External data source

Like the metadata source, but users pick data from a **data file** instead of an image.

- To upload a file, select **Upload CSV** and choose the file.
- To import a file regularly, select **Import CSV from FTP**, enter the FTP details, and set how often to import. Daily is common; match how often the data changes.

Then import the template fields and the CSV fields, and map each template field to a CSV column. The CSV field names come from the column headers. Use **CSV Row offset** to skip header or explanation rows before the data starts.

### DAM URL

On portals with the Assets extension, the **DAM URL** sets which entry point users pick images from in this template. The default is often all assets, but you can limit it to specific categories, for example only employee photos on a certificate template. Users can then pick images without upload rights.
