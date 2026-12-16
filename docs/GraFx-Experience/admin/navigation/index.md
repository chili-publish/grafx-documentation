# Navigation structure

Navigation in GraFx Experience is defined by the pages and folders you create and the order in which you place them. As an admin, you control the **hierarchy, grouping, labels, and visibility** of navigation items to match your audience and use cases.

## Main navigation

The **main navigation** is the primary horizontal menu users see at the top of the portal on desktop or equivalent primary navigation on mobile.

As an admin you decide:

- Which top-level pages appear here
- The order of navigation items
- Labels that are shown to users
- Whether certain pages are omitted from the navigation

Keep the main navigation focused — too many items make it harder for users to find what they need.

If you hide the home page from the main navigation, users still reach it through the space logo.

You set the look of the main navigation, including the logo and the alignment of the menu items, with **Edit components**. See [Page components](/GraFx-Experience/admin/page-components/#style-page-components-per-space).

## Sub-menu navigation

Sub-menus are created by placing pages inside **folders** in the page tree.

- Folders group related pages and create a second (or deeper) level of navigation
- Pages inside a folder appear in a dropdown or sub-menu under the folder’s label
- Navigation can be up to four levels deep: the main navigation and three levels of nested folders

Navigation depth and labels should reflect logical groupings so users navigate intuitively.

## Folders

A folder groups pages into a sub-menu. It has no content of its own, and a page can't hold sub-pages, so folders are the only way to add navigation levels.

To add a folder:

1. Click **Pages** in the page editor toolbar to open the page tree.
2. Click **Add** and select **Folder** under **Other**.
3. Drag the folder to its place in the tree.

Hover a folder in the page tree to open its menu:

| Action | What it does |
|---|---|
| **Folder settings** | Opens the general, access, and visibility settings |
| **Add blank page** | Adds a blank page inside the folder |
| **Add brand template** | Adds a page from a [brand template](/GraFx-Experience/admin/brand-templates/) inside the folder |
| **Add {Extension name} page** | Adds an extension page inside the folder |
| **Add external link** | Adds a link to an outside URL inside the folder |
| **Add folder** | Adds a nested folder, up to the maximum navigation depth |
| **Delete** | Removes the folder |

!!! warning "Empty a folder before you delete it"
    A folder that still holds pages can't be deleted. Move or delete its pages first.

A folder with no pages, or with only disabled pages, doesn't appear in the navigation.

### Folder settings

Folder settings work like [page settings](/GraFx-Experience/admin/pages/#page-settings):

| Group | Settings |
|---|---|
| **General** | **Title**, shown everywhere except the navigation, and **Navigation name**, shown in the menu |
| **Access** | **Use user groups from parent**, or **Select specific user groups**. Applies to the folder and the pages inside it, unless a page sets its own access |
| **Visibility** | **Enable folder**. A disabled folder and the pages inside it are hidden and can't be opened, even by users with access |

## Page vs navigation name

Each page has:

- A **Title** — internal admin label shown in the page tree
- A **Navigation name** — label shown in menus

Navigation names can differ from titles. Use clear, short navigation names to improve usability when screens have limited space.

## Visibility control

Admins can control visibility by page or folder:

- **Enabled / Disabled** — A disabled item does not appear in navigation or in direct links
- **Hide from navigation** — Page exists and is accessible by link but does not show in menus

Use visibility settings to control access paths and reduce clutter.

## Space-specific navigation

If you use multiple **spaces** or environments:

- Each space has its own navigation structure
- Pages and menus can differ per space
- Similar pages can have different navigation names in different spaces

Spaces let you tailor navigation to teams, regions, or business units.

## Best practices

- Limit top-level items to essential categories
- Use folders to group related pages logically
- Use clear, short navigation names that match user expectations
- Control visibility to simplify menus for each user group
- Review navigation with actual end users for clarity

---

Navigation is not fixed by the system — it is created by you through page order, folders, labels, and visibility settings. Done deliberately, it guides users to the right content quickly and consistently.
