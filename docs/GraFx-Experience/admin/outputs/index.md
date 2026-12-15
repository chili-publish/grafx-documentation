# Outputs

The **Outputs** page of the GraFx admin lists every file GraFx Experience generates: the previews made when you add a template or create a version, and the files produced from users' projects. Use it to follow generation and to find out why something failed.

## The outputs list

In the GraFx admin (**Admin Console** > **Extensions** > **Installed** > **GraFx**), go to **Outputs**.

| Column | What it shows |
|---|---|
| **Name** | The output name, often the project or template name with the layout or format |
| **Output type** | What the output is for, for example **Project preview** while a template is set up |
| **File type** | The generated format, for example **GIF** or **JPG** |
| **Status** | **Finished** when generation succeeded, **Failed** when it didn't |
| **Created at** | When the output job started |
| **Updated at** | When the status last changed |

Search by name or ID, or filter on **Status** and **Output type**. Click **Refresh** to reload the list, and use the **...** menu of a row for actions on one output.

Production outputs, the files sent to a [production channel](/GraFx-Experience/concepts/production-channels/), also have their own **Production outputs** view.

## Outputs and publishing

When you add a template or create a version, GraFx Experience generates a preview for every layout. **Publish** stays disabled until all of them are **Finished**. See [Publishing](/GraFx-Experience/concepts/template-versioning/#publishing).

Follow the progress on the template page or here. If an output fails, fix the cause, then generate the version again with **Resync**.

## When an output fails

A **Failed** status means the file wasn't generated. Common causes are:

- Output settings that are set up wrong in GraFx Studio
- A layout that isn't valid
- A temporary connection problem with CHILI GraFx

Open the failed item to read the error details that CHILI GraFx reported. Use them to correct the Design System in GraFx Studio or the output settings. See [Connect to CHILI GraFx](/GraFx-Experience/guides/connect-to-chili-grafx/).

## Who sees why something failed

Each person sees the reason for the failures that concern them:

| Who | Where they see the reason |
|---|---|
| **Admins** | Template preview, project preview, and production output failures, in the GraFx admin |
| **End users** | Their own project preview and download failures, in the editor and the projects list |
| **Order creators and print partners** | Production output failures, in the production output views |
