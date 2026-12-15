# Layouts exports & export settings

**Export settings** define how users can export documents: as PDF, as an image, or as an order to a print partner. **Exports** and **Export logs** show every export users started, and what happened to it.

Set up export profiles under **Export settings**, assign them to a [template](/GraFx-Publisher/layouts/templates/#export-options), then follow the results under **Exports** and **Export logs**.

## Export settings

Open **Admin Console** > **Extensions** > **Installed** > **Layouts** > **Export settings** to manage the export profiles you can assign to templates.

Documents export as **PDF** or as an image (**JPG** or **PNG**). PDFs can be processed with Enfocus **PitStop Server** for specific PDF flavors: high or low resolution, PDF/X-1a, PDF/X-4, with or without crop marks, and more.

Common export profiles are:

- Low-resolution PDF
- High-resolution PDF with crop marks
- High-resolution PDF without crop marks
- JPG
- PNG

Each template can offer different profiles to different user groups. For example, the design team can use every profile, while marketing only gets the high-resolution PDF with crop marks and print ordering.

### Create an export setting

1. Click **New export setting**.
2. Enter the details, including the right **CHILI export profile** for the type of document.
3. Click **Create**.

Then open the export setting to set these options:

| Option | What it does |
|---|---|
| **Document approval required** | The document must be **Approved** before it can be downloaded with this profile. The approvers are set in the template's [approval settings](/GraFx-Publisher/layouts/templates/#approval-settings) |
| **Lock after export** | Locks the document when the export starts, so it can't change once a production file exists. Common for print |
| **Receive email after export** | Emails the user who requested the export when the file is ready |

To let users order print instead of only downloading, connect the export profile to a [print partner](/GraFx-Publisher/layouts/print-partners/).

## Exports

**Admin Console** > **Extensions** > **Installed** > **Layouts** > **Exports** lists every export users started, with its status.

To relaunch a failed export, open the **...** menu of the export, select **Relaunch**, and confirm.

## Export logs

**Admin Console** > **Extensions** > **Installed** > **Layouts** > **Export logs** lists the log entries of all exports in one place. When an export goes wrong, it shows what failed and when.

Use both pages together: **Exports** to see the jobs and relaunch failed ones, **Export logs** to see the technical details behind a failure. Include the relevant log entries when you contact support.
