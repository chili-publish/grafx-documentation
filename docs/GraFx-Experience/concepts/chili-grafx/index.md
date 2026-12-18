# CHILI GraFx in GraFx Experience

GraFx Experience is part of the CHILI GraFx platform. It works directly with your CHILI GraFx environment, and makes Design Systems from GraFx Studio available to portal users as campaigns.

CHILI publish does the initial setup. After that, colleagues, partners, or customers can add templates, manage access, and configure output channels.

## How it fits together

GraFx Experience is the branded portal that end users interact with. Behind it, your CHILI GraFx environment holds the Design Systems and generates the output.

When an end user opens a campaign and starts editing, GraFx Experience loads the Design System from GraFx Studio and presents it inside the portal's editing experience. When the user produces output, the request is sent to your CHILI GraFx environment to generate the file.

## What admins manage

Admins manage this in the **GraFx admin**: in the **Admin Console**, open **Extensions** > **Installed** > **GraFx**. The key objects are:

![The GraFx admin showing the main navigation with Templates, Fields, Production Channels, and Settings](ge4.png){.screenshot-full}

**Templates**
A template is a record in the GraFx admin that points to a Design System in GraFx Studio. It holds metadata (name, description, status, main visual) and configuration (field values, workflow settings). Every template of your CHILI GraFx environment is added automatically with the status **Needs configuration**, hidden from users until an admin configures and activates it. Templates appear to end users as campaigns in the portal.

**Fields**
Reusable metadata elements that can be attached to templates, projects, production channels, and outputs. Fields serve two purposes: categorizing content for search and filtering, and controlling which user groups can access which templates. See [Fields](/GraFx-Experience/concepts/fields/) for details.

**Template versioning**
Templates support a draft and published version cycle. After a change in GraFx Studio, an admin creates a new version, which is staged as a draft before being published to users. See [Template versioning](/GraFx-Experience/concepts/template-versioning/) for details.

**Production channels**
Define where output goes after a user finishes personalizing a template — a download, a print partner, or a digital endpoint. See [Production channels](/GraFx-Experience/concepts/production-channels/) for details.

**Projects**
When an end user creates a project from a campaign, the result is a named, saved instance of a template with the user's chosen layouts and variable values. Admins can monitor all projects across the platform from the GraFx admin.

**Outputs**
Every file GraFx Experience generates, from template previews to production files, is listed with its status and, when it failed, the reason. See [Outputs](/GraFx-Experience/admin/outputs/).

Each template also has a status that decides whether users can see it. See [Template status](/GraFx-Experience/concepts/template-status/).

## Settings are read live from CHILI GraFx

GraFx Experience reads the following from your CHILI GraFx environment each time it needs them, so a change in CHILI GraFx applies without any action in GraFx Experience:

- **GraFx Studio version** — the next editing session that opens runs on the version set in the [environment settings](/CHILI-GraFx/guides/manage-environment-version/). A session that is already open keeps its version.
- **User interfaces and output settings** — the next settings view, preview or output uses the changed value.

If CHILI GraFx can't be reached, GraFx Experience uses the last values it read successfully, and the editor shows a warning. When no earlier values exist, the editor loads the latest GraFx Studio version.

## Preview output settings

Template and project previews are generated with an output setting per layout intent. Choose them in the GraFx admin:

| Setting | Used for previews of |
|---|---|
| Digital static output setting | Digital static layouts |
| Digital animated output setting | Digital animated layouts |
| Print output setting | Print layouts |

When nothing is selected, previews use the standard JPG setting. To follow preview generation, see [Outputs](/GraFx-Experience/admin/outputs/).
