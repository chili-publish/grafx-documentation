# Permission groups

Permission groups control who can see and do what with the CHILI GraFx resources in GraFx Experience: templates, projects, production channels, and production outputs. You assign each permission group to a user group, so every member of that user group gets its rules.

Permission groups work on top of page access. A user first needs access to the page where a resource appears. See [Roles & permissions](/GraFx-Experience/overview/roles-permissions/) and [Visibility & access](/GraFx-Experience/admin/page-visibility/).

!!! note "No permission groups, no restrictions"
    As long as you haven't created any permission groups, every action is allowed for everyone. Permission groups only restrict access once you configure them.

## What a permission group defines

| Part | What it does |
|---|---|
| **User group** | The user group the rules apply to |
| **Weight** | The priority when a user is in several user groups. The higher weight wins |
| **Content resources** | The resources it controls: **Template**, **Project**, **Production channel**, **Production output** |
| **Field-based visibility** | Which items of a resource the group sees, based on fields |
| **Allowed actions** | What the group can do with each resource. Unselected actions are denied |

## Create a permission group

1. Go to **Admin Console** > **Settings** > **Fields and permissions** > **Permissions**.
2. Click **Create**.
3. Select the **User group** and set the **Weight**.
4. Under **Content resources**, add each resource you want to control.
5. For each resource, add field-based visibility rules if needed, for example to limit projects to one region.
6. Select the **Allowed actions** for each resource.
7. Click **Save**.
8. Click **Test permissions** to check the result for a real user and resource.

The list of permission groups shows each **User group**, its **Weight**, and its **Resource configurations**. Click a row, or use the **...** menu, to edit or delete a permission group.

!!! tip "Templates and projects use the same model"
    Field rules and actions work the same way for templates and projects. When you roll out access per region or brand, configure both: a field filter on templates applies in the same way to projects that use the same fields.

## Weight

When a user belongs to several user groups, every matching permission group is evaluated, and the highest weight wins in a conflict.

| Example | Weight |
|---|---|
| Global manager | 100 |
| Region manager | 90 |

A user in both groups gets the rules of **Global manager**. Where you can, cover everything one profile needs in a single permission group, instead of relying on several overlapping ones.

## Field-based visibility

Field-based rules use fields of type **user group**, such as region, brand, business unit, or market. See [Fields](/GraFx-Experience/concepts/fields/).

| Setting | Effect |
|---|---|
| Region = **All values** | The user sees every project with any region |
| Region = **EMEA** | The user only sees projects with the EMEA region |

Without fields, a rule applies to every item of that resource.

## Allowed actions

Actions are checked in two places:

| Where | What it controls |
|---|---|
| **Portal pages** | What users see and can do on pages with GraFx components: browse templates, create and edit projects, download or send output |
| **Admin Console** | What users can do in the GraFx admin: add templates, publish versions, manage production channels |

The same action name can control different things in each place. **View** on a template shows it in the **GraFx Content Exploration** component on a page. **Create** on a template allows **New template** in the GraFx admin, under **Admin Console** > **Extensions** > **Installed** > **GraFx**.

When a user lacks an action, its control stays visible but disabled. Users see the feature exists, but can't use it.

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

## Good practice

- Give higher weights to broad, global roles, and lower weights to local or restricted ones.
- Use field-based rules instead of creating many user groups.
- Check your setup regularly with **Test permissions**.
- Document your permission structure internally.
