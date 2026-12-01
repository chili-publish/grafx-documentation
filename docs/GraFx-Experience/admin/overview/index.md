# Admin overview

Admins control the setup and governance of **GraFx Experience**.  
You define access, structure content, and shape what end users see and do.

## Users & groups

Users are organized into **groups**. Groups determine what users can see and do in Experience.

- Invite users and assign roles: **User** or **Admin** (tenant admin).
- Add users to groups that grant specific access.
- Edit or remove users, roles, and group memberships.
- Suspend or re-enable users.

!!! note
    The **Account Owner** role cannot be assigned by invitation. There is exactly one Account Owner per portal, and ownership can only be transferred to a user who has already joined.

Group configuration is the primary mechanism for managing access. See [Users & groups](/GraFx-Experience/admin/users-and-groups/).

## Permissions control

Permissions are always set at the group level.  
Permissions determine:

- Which pages and spaces a group can access
- Which Design Systems are available
- What actions (view, create, export) are allowed

Users only see and do what they are permitted through their group memberships. For templates, projects, production channels, and production outputs, see [Permission groups](/GraFx-Experience/admin/permission-groups/).

## Pages & navigation

Admins build the front-end structure for users:

- Create and edit pages
- Arrange pages in navigation
- Set page access by group
- Rename and reorder pages
- Enable or disable pages

Pages form the navigable portal; disabled pages are hidden even if linked. See [Pages](/GraFx-Experience/admin/pages/).

## Spaces & environments

Spaces let you segment content for different audiences or scenarios:

- Create specific spaces (e.g., by team, region, brand)
- Configure navigation and pages per space
- Assign group access per space
- Use launch behaviors to direct users into a space

Spaces help map organizational structure into the portal. See [Spaces](/GraFx-Experience/admin/spaces/).

## Design Systems integration

Design Systems built in **GraFx Studio** power end-user execution. Admin tasks include:

- Register Design Systems for Experience
- Map which variables appear in the UI
- Control how inputs are exposed to users

This determines how users personalize content in a governed way.

## Extensions

Extensions add functionality to your portal:

- Activate the **GraFx Experience layer** extension
- Enable other extensions (media, translations)
- Configure how extensions are presented

Extensions extend the portal’s capabilities beyond the core. See [Extensions](/GraFx-Experience/concepts/extensions/).

## Branding & login

Admins control the portal’s look and first impression:

- Customize the login page for your organization
- Apply brand identity (logos, colors, visuals)
- Configure post-login behavior and redirect pages

Branding and login setup reinforce your corporate presence. See [Branding & login](/GraFx-Experience/admin/branding/) for where each image is set and how it is stored.

Admin configuration determines the look and behavior of the Experience portal — there is no fixed UI, only what you build.

## Admin Console home

When you open the **Admin Console**, you land on **Overview**. You can return to it at any time from the left sidebar.

The **Platform** section summarizes your portal:

| Stat | What it shows |
|---|---|
| **Users** | The number of user accounts |
| **Pages** | The number of pages across all spaces |
| **Admins** | The number of users with the Admin role |
| **Spaces** | The spaces you created, against your license limit |

The **Extensions** section only shows blocks for the extensions on your license. When the CHILI GraFx extension is enabled, it shows:

| Stat | What it shows |
|---|---|
| **Templates** | **Active** templates against your license limit, as `x of x in use`. Only active templates count toward the limit |
| **Total templates** | Every template, whatever its status, with the number of inactive and expired ones below |
| **Total projects** | Projects users created from templates, across all spaces |
| **Template preview** | Template previews generated |
| **Layout preview** | Project layout previews generated |
| **Downloads** | Downloads generated |
| **Production outputs** | Production outputs rendered |

When you reach your template limit, set unused templates to inactive before you add new ones. **Total templates** matches the number of templates in the extension's **Templates** list without filters.

At the bottom, **More resources** links to the documentation, to support, and to sales for licensing questions.