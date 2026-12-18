# Permission groups

Permission groups decide **what** users can do with the CHILI GraFx resources in GraFx Experience (templates, projects, production channels, and production outputs) and **which items** they can do it on. You link each permission group to a user group, so every member of that user group gets its rules.

Permission groups work on top of page access. A user first needs access to the page where a resource appears. See [Roles & permissions](/GraFx-Experience/overview/roles-permissions/) and [Visibility & access](/GraFx-Experience/admin/page-visibility/).

!!! note "No permission groups, no restrictions"
    As long as you haven't created any permission groups, everyone can do everything. Permission groups only start restricting once you create the first one.

## How it works

Access is built from three building blocks:

| Building block | What it decides | Set where | Examples |
|---|---|---|---|
| **Role** | Access to the **Admin Console** | Per user | **User**, **Admin**, **Account Owner** |
| **Function group** | **What** its members may do | A permission group linked to the user group | Internal marketing, Creative hub, Resellers |
| **Scope group** | **Which items** a rule applies to | The value of a user group field on items | EMEA, Americas, Business unit 1 |

Function groups and scope groups are both ordinary [user groups](/GraFx-Experience/admin/users-and-groups/). The difference is only the job you give them.

Two rules always hold:

1. **Permissions go to groups, never to people.** You add people to user groups, and the groups carry the permissions. A user in several groups gets the combined access of all of them.
2. **Access = function × scope.** The function group says what someone may do. Their scope groups say which items that applies to.

!!! example
    Anna is in **Internal marketing**, **EMEA**, and **Business unit 1**. She can create projects from the templates shared with her, but she only sees projects labelled both **EMEA** and **Business unit 1**.

## What a permission group defines

| Part | What it does |
|---|---|
| **User group** | The user group the rules apply to: the function group |
| **Weight** | The priority when a user is in several user groups. The higher weight wins |
| **Content resources** | The resources it controls: **Template**, **Project**, **Production channel**, **Production output** |
| **Field filters** | Which items of a resource the rule applies to, based on fields. See [Scope](#field-based-visibility) |
| **Allowed actions** | What the group can do with each resource. Actions that aren't selected are denied |

## Create a permission group

1. Go to **Admin Console** > **Settings** > **Permissions**.
2. Click **Create**.
3. Select the **User group** this permission group applies to: the function group.
4. Set the **Weight**.
5. Under **Content resources**, add each resource you want to control.
6. For each resource, add field filters if you want to limit the scope, and select the **Allowed actions**.
7. Click **Save**.
8. Click **Test permissions** to check the result for a real user and resource.

The list of permission groups shows each **User group**, its **Weight**, and its **Resource configurations**. Click a row, or use the **...** menu, to edit or delete a permission group.

!!! tip "Templates and projects use the same model"
    Field filters and actions work the same way for templates and projects. When you roll out access per region or brand, configure both: a field filter on templates applies in the same way to projects that use the same fields.

## Scope: which items a rule applies to { #field-based-visibility }

Field filters set the scope of a rule. A field filter uses a field of type **user group**, such as region, brand, or business unit, that is set on templates and projects. See [Fields](/GraFx-Experience/concepts/fields/).

| Field filter | The rule applies to |
|---|---|
| No field filter | **All** items of that resource |
| Field set to **User's groups** | Only items labelled with one of the user's own groups for that field |
| Field set to **All values** | All items, whatever their value for that field |
| Field set to **Specific field values**, such as **EMEA** | Only items with those values |

What a user sees is the overlap between their scope groups and the values on an item. A user scoped to **EMEA** and **Business unit 1** only sees items labelled with **both**.

!!! tip "One function group instead of many"
    Use field filters instead of a separate permission group per region or brand. One **Internal marketing** group, scoped by region and business unit, replaces many near-identical groups.

## Weight

Every permission group has a weight. When a user is in several user groups whose rules conflict, the rule of the permission group with the **higher weight** wins.

| Permission group | Weight |
|---|---|
| Creative hub | 100 |
| Internal marketing | 50 |
| Resellers | 10 |

A user in both **Creative hub** and **Internal marketing** gets the **Creative hub** rule wherever the two disagree. Give broad functions a higher weight than narrow ones.

### How GraFx Experience decides

1. It finds every user group the user belongs to.
2. It finds the permission groups linked to those user groups.
3. Where rules conflict, it takes the rule with the highest weight.
4. It filters the items with the field filters: the scope.
5. It allows only the selected actions on those items.

Users always keep access to what they created. See [Your own resources](#your-own-resources).

## Allowed actions

Actions are checked in two places:

| Where | What it controls |
|---|---|
| **Portal pages** | What users see and can do on pages with GraFx components: browse templates, create and edit projects, download or send output |
| **Admin Console** | What users can do in the GraFx admin: add templates, publish versions, manage production channels |

The same action name can control different things in each place. **View** on a template shows it in the **GraFx Content Exploration** component on a page. **Create** on a template allows **New template** in the GraFx admin, under **Admin Console** > **Extensions** > **Installed** > **GraFx**.

When a user lacks an action, its control stays visible but disabled. Users see the feature exists, but can't use it.

Permission groups cover these four resources only. Users, groups, and extensions in the **Admin Console** depend on the role: Admins and the Account Owner have full access to the **Admin Console**.

### Template

| Action | On portal pages | In the Admin Console |
|---|---|---|
| **View** | Browse templates in GraFx Content Exploration | |
| **Create** | | Add templates and create new template versions |
| **Update** | | Edit templates and their configuration |
| **Delete** | | Delete templates |
| **Publish** | | Publish a template version once its outputs are generated |

### Project

| Action | On portal pages | In the Admin Console |
|---|---|---|
| **View** | See projects in GraFx Projects, within the component's mode and field filters | |
| **Create** | Start a project from a template, or duplicate a project | |
| **Update** | Open and edit a project | |
| **Delete** | Remove a project | |
| **Approve** | Approve a project in an approval workflow | |
| **Output** | Download project files, or send a project to a production channel | |

### Production channel

Production channels are managed in the Admin Console only. When users send a project to production, they pick from the channels admins set up, and that is controlled by **Output** on **Project**.

| Action | In the Admin Console |
|---|---|
| **Create** | Add production channels |
| **Update** | Edit a production channel. Also needed to open one |
| **Delete** | Delete production channels |

### Production output

| Action | On portal pages | In the Admin Console |
|---|---|---|
| **View** | See production outputs in GraFx Production Output | |
| **Create** | | Create production output records |
| **Update** | | Edit production output details |
| **Delete** | | Delete production outputs |
| **Approve** | | Approve production outputs in a workflow |

## Your own resources

Users keep access to what they created, even when their permission group would deny it. For example, a user who created a project can view, edit, and output it, even if their group only allows **View** on projects.

Use **Test permissions** to check how ownership and group rules combine for a user and a resource.

## Example setup

This example uses three functions and two scope fields. Use it as a starting point, and adjust it to how your organization works.

**Scope fields**

| Field (type user group) | Separates | Values |
|---|---|---|
| **Region** | Markets | EMEA, Americas, APAC |
| **Business unit** | Brands or divisions | Business unit 1, Business unit 2 |

**Functions**

- **Internal marketing**: your own marketing teams. They create campaign projects from ready-made templates, within their own region and business unit. They don't build templates.
- **Creative hub**: the central studio. They build and test templates and support everyone, across all regions and business units.
- **Resellers**: external partners. They only work with the templates shared with them, and only see their own projects.

**Permission matrix**

✅ all items · 🔶 limited to the user's scope groups · — no access

| Function | Weight | Template | Project | Production output |
|---|---|---|---|---|
| **Internal marketing** | 50 | View 🔶 | View, Create, Update 🔶 | View, Create 🔶 |
| **Creative hub** | 100 | View, Create, Update, Delete, Publish ✅ | All actions ✅ | All actions ✅ |
| **Resellers** | 10 | View 🔶 | View, Create, Update 🔶, own projects only | View, Create 🔶 |

## Add a new user

1. Give the user the **User** role. Keep **Admin** and **Account Owner** for the people who manage the portal.
2. Add **one function group**, for example **Internal marketing**.
3. Add their **scope groups**, for example one region and one business unit. Skip this for functions that work across all scopes, such as **Creative hub**.
4. Run **Test permissions** for that user before they start.

For how to invite users and add them to groups, see [Users & groups](/GraFx-Experience/admin/users-and-groups/#invite-users).

## Good practice

- Give permissions to groups, never to individual users.
- Give broad functions a higher weight than narrow ones.
- Use field filters instead of many near-identical permission groups.
- Check your setup with **Test permissions** after every change.
- Document your permission matrix internally, using the example above as a template.
