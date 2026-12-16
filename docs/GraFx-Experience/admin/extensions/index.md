# Manage extensions

Admins manage the extensions installed on the portal in the **Admin Console**. For what extensions are, see [Extensions](/GraFx-Experience/concepts/extensions/).

## Open an extension

Go to **Admin Console** > **Extensions** > **Installed**, and click an extension's name or icon. Some extensions also offer quick actions in the row menu of the list.

Every extension opens on a detail page with the same layout:

| Area | What you find |
|---|---|
| **Header** | Extension name and short description |
| **Side navigation** | Sections such as **Authentication** and **Settings** |
| **Main panel** | Forms and tables for the selected section |
| **Save bar** | Appears when you have unsaved changes. Click **Save changes** before you leave the page |

An extension that works per space may ask you to select a space before its settings apply.

If an extension you expect is missing under **Installed**, contact CHILI publish.

## Authentication and settings

Extensions that connect to an external service usually have:

- **Authentication**: client IDs, secrets, endpoints, and redirect URIs
- **Settings**: how the extension behaves once connected

When an extension needs both, save **Authentication** first, then configure **Settings**. Get the values from your CHILI publish contact or your IT team.

If an extension signs in to an external platform with OAuth, your IT team registers its **redirect URIs** in the app registration on that platform, such as Microsoft Entra ID or CHILI GraFx. You can add up to three redirect URIs per extension.

!!! warning "Redirect URIs must match exactly"
    Copy each redirect URI exactly as GraFx Experience shows it, including `https`, trailing slashes, and paths. A mismatch makes sign-in or setup fail.

Extensions that connect from a server keep their connection with rolling refresh tokens. See [OAuth refresh tokens](/GraFx-Developers/grafx-experience/authentication/#oauth-refresh-tokens).

## Extension pages

Each extension page in the portal has two sets of settings:

| Settings | Opened from | Controls |
|---|---|---|
| **Extension settings** | **Configure** in the page editor | What the extension shows and how it behaves |
| **Page settings** | **⋯** next to the page, then **Page settings** | Title, navigation name, access, and menu visibility |

Extension settings are stored per page, so two pages of the same type can use different options, such as a different filter. The settings are kept when you export or import page JSON. See [Extension pages](/GraFx-Experience/admin/pages/#extension-pages).

!!! tip "Check both"
    A page can be configured correctly and still be hidden if it is disabled in **Page settings** or if a parent folder restricts access. See [Visibility & access](/GraFx-Experience/admin/page-visibility/).
