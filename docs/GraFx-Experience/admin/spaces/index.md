# Spaces

A space is a separate area within one GraFx Experience portal, with its own page tree, navigation, styling, access, and content. Use spaces to mirror how your organization is set up.

## When to use spaces

| Use case | Example |
|---|---|
| **Brands or sub-brands** | One space per brand in a multibrand organization |
| **Departments** | Marketing, Sales, and HR each get their own space |
| **Regions** | Separate spaces for EMEA, the Americas, and APAC |
| **Languages** | An English space and a Dutch space with parallel content |
| **Simpler permissions** | Several small spaces instead of many access rules in one large page tree |

Each space can differ in its [page component styling](/GraFx-Experience/admin/page-components/#style-page-components-per-space), its [page tree](/GraFx-Experience/admin/navigation/), its access, and its content and language. Whether you use several spaces or one space with a deeper page tree is usually decided during onboarding with CHILI publish.

The number of spaces you can create depends on your license. To add more, contact CHILI publish.

## The launchpad

The launchpad is a page with a tile for every space a user can open.

- Users with access to **several spaces** land on the launchpad after they sign in, unless their user group has a [redirect on login](/GraFx-Experience/admin/users-and-groups/#create-a-user-group).
- Users with access to **one space** skip the launchpad and go straight to that space.

Users move to a space by:

- Selecting it on the launchpad
- Using the menu in the upper left of any space
- Following a direct link to a page in the space
- Selecting **Launch space** in the space's menu in the **Admin Console** (admins only)

## Create a space

1. Go to **Admin Console** > **Spaces**.
2. Click **Create new space**.
3. Fill in the settings:

    | Setting | Description |
    |---|---|
    | **Space name** | A name users recognize on the launchpad |
    | **Access** | The user groups that can open this space. Select **All users** to open it to everyone |
    | **Space image** | The image on the launchpad tile |
    | **Launchpad tile options** | Show or hide the name on the tile. Hide it when your image already contains the name |

4. Click **Save**.

The space logo and favicon are set here too. See [Branding & login](/GraFx-Experience/admin/branding/#where-branding-images-are-set).

A new space comes with some starter content. Reuse it as a starting point, or remove it and start from scratch.

## Edit or delete a space

To edit a space, go to **Admin Console** > **Spaces**, click its **edit** button, change the name, access, image, or tile options, and click **Save**.

The menu next to each space also offers **Launch space** and **Delete**.

!!! danger "Deleting a space can't be undone"
    Deleting a space permanently removes all its pages, navigation, and settings. Export the pages you want to keep first. See [Reuse a page in another space](/GraFx-Experience/admin/pages/#reuse-a-page-in-another-space).

## Good practice

- Agree on a naming convention before you create spaces.
- Use recognizable images, so users find the right tile on the launchpad.
- Give access through user groups, not individual users.
- Review who can open each space regularly.
