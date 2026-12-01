# Pages

Admins build the pages of a **GraFx Experience** portal with **GraFx Portal Builder**. Pages hold the content users browse, such as brand guidelines, campaign information, onboarding material, or a partner portal, and the page tree you build becomes the portal's navigation.

Each space has its own page tree. Users only see the pages they have access to. See [Visibility & access](/GraFx-Experience/admin/page-visibility/).

## Page editor

To edit a page:

1. While logged in as an admin, open the page.
2. Click the **edit (pencil) icon** in the lower right.

The page opens in the page editor.

The toolbar on the left holds the main actions:

| Control | What it does |
|---|---|
| **Add** | Adds a page component to the current page |
| **Pages** | Opens the page tree, where you add, order, and configure pages and folders |
| **Edit components** | Sets the look of each page component for the whole space. See [Page components](/GraFx-Experience/admin/page-components/#style-page-components-per-space) |

The top bar holds the page-level actions:

| Control | What it does |
|---|---|
| **Translations** | Switches the language you edit. See [Translations](/GraFx-Experience/extensions/translations/#translate-page-content) |
| **Import / export** | Downloads the page as JSON, or fills it from a JSON file. See [Reuse a page in another space](#reuse-a-page-in-another-space) |
| **Save** | Stores your changes as a draft. Users don't see them yet |
| **Save & Publish** | Publishes your changes. See [Publish changes](#publish-changes) |

### Publish changes

Use **Save** while you work. When the content is ready for users, open the **Save & Publish** menu:

| Option | When to use |
|---|---|
| **Publish this page** | Publish only the page you are editing: its content, navigation entry, and translations |
| **Publish all pages** | Publish every unpublished change in the space, after you edited several pages, folders, or translations |

Users see published changes according to page access and their language. Unpublished changes stay in the editor. If you switch to another page with unsaved or unpublished changes, the editor warns you first.

## Add a page

1. Click **Pages** in the toolbar to open the page tree.
2. Click **Add** and pick a page type.
3. Enter a title and navigation name in the [page settings](#page-settings).
4. Drag the page to where it belongs in the tree.

To add a page inside a folder, use the folder's menu. See [Folders](/GraFx-Experience/admin/navigation/#folders).

To edit an existing page, select it in the page tree. Its content opens in the editor.

## Page types

The **Add** menu groups the page types under **Platform pages**, **Extension pages**, and **Other**:

| Page type | Group | What it holds |
|---|---|---|
| **Blank page** | Platform pages | [Page components](/GraFx-Experience/admin/page-components/) you add and edit freely. GraFx components, such as campaigns, projects, and output, can sit on a blank page next to other content |
| **Brand template** | Platform pages | A blank page filled with a ready-made layout. See [Brand templates](/GraFx-Experience/admin/brand-templates/) |
| **{Extension name} page** | Extension pages | Content from an installed extension, set up with **Configure**. See [Extension pages](#extension-pages) |
| **External link** | Other | A navigation item that opens an outside URL in a new tab |
| **Folder** | Other | Groups pages in the navigation. A folder holds no content of its own. See [Folders](/GraFx-Experience/admin/navigation/#folders) |

Which extension page types you see depends on the extensions installed on your portal.

### Extension pages

An extension page shows content from an installed extension. You configure it rather than build it:

- **Configure** replaces **Add** on an extension page and opens the extension's settings for that page.
- You can't add page components to an extension page.
- An extension's widget only works on its own page type. You can't place it on a blank page.

To configure an extension page:

1. Select the extension page in the page tree.
2. Click **Configure**, change the settings, and click **Save**.
3. To change the title, access, or visibility, open the [page settings](#page-settings).
4. Click **Save & Publish**.

An extension page type only appears in the **Add** menu when its extension is installed, enabled, and has experience pages turned on. If one is missing, check **Admin Console** > **Extensions** > **Installed**. For how extension settings and page settings work together, see [Extensions](/GraFx-Experience/concepts/extensions/#how-extensions-appear-in-the-portal).

### External links

After you add an external link, open its page settings and enter the **External URL** under **General**. Users open the link in a new tab from the navigation.

An external link has no content, so selecting it in the page tree doesn't open the editor. You can also add one inside a folder with **Add external link** in the folder's menu.

## Page tree management

Drag pages and folders to reorder them. A page can't hold sub-pages: use [folders](/GraFx-Experience/admin/navigation/#folders) for more navigation levels.

Hover a page in the page tree to open its menu. From there you can:

- Open **Page settings**, to rename, restrict, or disable the page
- **Duplicate** the page
- **Delete** the page

!!! warning "Deleted pages can't be restored"
    Deleting a page is permanent. Duplicate it first if you want to keep a copy.

## Page settings

Open the menu next to a page and select **Page settings**. The settings come in three groups.

### General

| Field | Description |
|---|---|
| **Title** | Name of the page, shown in the page tree and everywhere except the navigation |
| **Navigation name** | Label shown in the navigation menu |
| **External URL** | External links only: the URL that opens in a new tab |

The title and navigation name can differ. When several spaces each have an overview page, put the space name in each title, so you pick the right page when you link to it.

### Access

| Option | Description |
|---|---|
| **Use user groups from parent** | Inherit access from the parent folder, or from the space for a top-level page. This is the default |
| **Select specific user groups** | Only members of the selected groups see the page |

See [Visibility & access](/GraFx-Experience/admin/page-visibility/) and [Roles & permissions](/GraFx-Experience/overview/roles-permissions/).

### Visibility

| Option | Description |
|---|---|
| **Enable page** | When off, the page is hidden and can't be opened, not even by direct link |
| **Hide from navigation menu** | The page stays reachable by direct link but isn't listed in the navigation |

## Reuse a page in another space

To reuse a page in the same space, duplicate it. To reuse it in another space or another installation, or to keep a backup, export it as JSON:

1. Open the page in the page editor.
2. Use **Import / export** to download the page as a JSON file.
3. In the target space, add a new page.
4. Use **Import / export** to upload the JSON file.

The imported page takes the styling of the target space. Page component styles, colors, and typography follow the space you import into, not the space you exported from.

!!! warning "Re-upload images after an import"
    Images on an imported page still point to the files in the original installation. If those files are removed, the images break. Re-upload each image on the new page, then publish it.
