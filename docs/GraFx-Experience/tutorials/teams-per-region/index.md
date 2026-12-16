# Permissions: Teams per region

This permissions tutorial builds on [One team, one brand](/GraFx-Experience/tutorials/one-team/). Your brand now has a central brand team and marketing teams in three regions. Each region works on its own templates and projects, and the brand team works on everything.

The permissions tutorials go from simple to advanced:

- [One team, one brand](/GraFx-Experience/tutorials/one-team/)
- **Teams per region** (this tutorial)
- [Brands and partners](/GraFx-Experience/tutorials/brands-and-partners/)

## The scenario

| Who | What they do | Which items |
|---|---|---|
| Brand team | Build and publish templates, approve projects, follow production | Everything |
| Regional marketing in EMEA, the Americas, and APAC | Create projects and download output | Their own region's templates and projects, plus shared templates |

**What you set up:**

- Two user group types, **Function** and **Region**, to keep the two kinds of groups apart
- Two function groups, **Brand team** and **Regional marketing**, that decide what members may do
- Three scope groups, **EMEA**, **Americas**, and **APAC**, that decide which items members work on
- A **Region** field on templates and projects
- Two permission groups with different weights

Access is function × scope: a regional marketer in **Regional marketing** and **EMEA** creates projects, but only on EMEA items. See [How permission groups work](/GraFx-Experience/admin/permission-groups/#how-it-works).

## Before you start

- You finished [One team, one brand](/GraFx-Experience/tutorials/one-team/), or have a similar setup.
- You have the **Admin** or **Account Owner** role.
- Several templates are active, some for one region and some shared by all regions.
- You have a test user who isn't an admin.

## Step 1: Plan the groups

Write down who gets which groups before you create anything. Every user gets one function group, plus the scope groups they work in:

| Person | Function group | Scope groups |
|---|---|---|
| A member of the brand team | Brand team | None: the brand team works across all regions |
| A marketer in Paris | Regional marketing | EMEA |
| A marketer in New York | Regional marketing | Americas |
| A marketer who covers two regions | Regional marketing | EMEA, APAC |

## Step 2: Add the user group types

1. Go to **Admin Console** > **Settings** > **Advanced**.
2. Under **Types**, click **Add row** and enter **Function**.
3. Click **Add row** again and enter **Region**.
4. Click **Save changes**.

![The User group types table in Advanced settings, with the new rows Function and Region](t2-01.png){.screenshot-full}

## Step 3: Create the user groups

1. Go to **Admin Console** > **Users and groups** > **User groups** and click **Create**.
2. Create the five groups:

    | Group name | User group type | Redirect on login |
    |---|---|---|
    | Brand team | Function | Your campaigns page |
    | Regional marketing | Function | None |
    | EMEA | Region | None |
    | Americas | Region | None |
    | APAC | Region | None |

![The User groups list with Brand team, Regional marketing, EMEA, Americas, and APAC, and their user group type](t2-02.png){.screenshot-full}

A user in several groups gets no redirect on login. Regional marketers are always in at least two groups, so a redirect on their groups has no effect. See [Create a user group](/GraFx-Experience/admin/users-and-groups/#create-a-user-group).

## Step 4: Put people in their groups

For new people, send one invitation per region, because everyone in one invitation gets the same groups:

1. Go to **All users** and click **Invite**.
2. Enter the addresses of the EMEA marketers.
3. Choose **User**, then click **Add groups**.
4. Select **Regional marketing** and **EMEA**, then click **Send invite**.
5. Repeat for the Americas and APAC.

For people who already have an account, such as the **Marketing** group from One team, one brand:

1. Open the **EMEA** group in **User groups**.
2. Click **Add users** and select the EMEA marketers.
3. Do the same in **Regional marketing** and the other regions.
4. Remove them from **Marketing** with **Remove from group** in the **...** menu of their row.

![The member list of the EMEA group, with the Add users button](t2-03.png){.screenshot-full}

Put your test user in **Regional marketing** and **EMEA**.

## Step 5: Create the Region field

A field of type **User Group** labels templates and projects with scope groups.

1. Go to **Admin Console** > **Settings** > **Fields** and click **Create**.
2. Fill in:

    | Setting | Value |
    |---|---|
    | **System name** | region |
    | **Name** | Region |
    | **Description** | The regions a template or project belongs to |
    | **Type** | User group |
    | **User group type** | Region |
    | **Used on** | Template, Project |

3. Click **Save**.

![The Create field form filled in for Region, with type User group, used on template and project](t2-04.png){.screenshot-full}

See [Manage fields](/GraFx-Experience/guides/manage-fields/).

## Step 6: Label the templates

1. Go to the GraFx admin: **Admin Console** > **Extensions** > **Installed** > **GraFx**, then **Templates**.
2. Open a template, and on the **General** tab, find **Field values**.
3. Set **Region**:
    - For a template of one region, select that region, for example **EMEA**.
    - For a shared template, select **EMEA**, **Americas**, and **APAC**.
4. Click **Save**.
5. Repeat for every template.

![The Field values section of a template, with EMEA selected for Region](t2-05.png){.screenshot-full}

Projects created from a template take over its field values, so a project made from an EMEA template is an EMEA project.

!!! tip "Label every template"
    A template with no value for any user group field is visible to everyone. Give each template at least one region.

## Step 7: Create the permission groups

You create one permission group per function group, not one per region. The **Region** field filter limits each regional marketer to their own regions.

1. Go to **Admin Console** > **Settings** > **Permissions** and click **Create**.
2. Create **Brand team**:

    | Setting | Value |
    |---|---|
    | **User group** | Brand team |
    | **Weight** | 100 |
    | **Template** | No field filter. Actions: **View**, **Create**, **Update**, **Delete**, **Publish** |
    | **Project** | No field filter. Actions: all |
    | **Production output** | No field filter. Actions: **View** |

3. Click **Save**, then click **Create** again.
4. Create **Regional marketing**:

    | Setting | Value |
    |---|---|
    | **User group** | Regional marketing |
    | **Weight** | 50 |
    | **Template** | Field filter: **Region**, **User's groups**. Actions: **View** |
    | **Project** | Field filter: **Region**, **User's groups**. Actions: **View**, **Create**, **Update**, **Output** |

5. Click **Save**.

![The permission group form for Regional marketing, with the Region field filter on Template and Project, and View, Create, Update, and Output on Project](t2-06.png){.screenshot-full}

![The list of permission groups, with Brand team at weight 100 and Regional marketing at weight 50](t2-07.png){.screenshot-full}

Without a field filter, a rule applies to every item, so the brand team works across all regions. With the **Region** filter, each regional marketer only sees the items labelled with one of their own regions. If someone is in both function groups, the **Brand team** rules win, because their weight is higher. See [Weight](/GraFx-Experience/admin/permission-groups/#weight).

## Step 8: Test the permissions

1. In the list of permission groups, click **Test permissions**.
2. Select your test user, **Template** as **Resource Type**, and **View** as **Action**.
3. Select **Test on a specific template instance**, select an EMEA template, and click **Check Permission**. Check that the result is **Allowed**.
4. Select an APAC template, and click **Check Permission** again. Check that **View** isn't allowed.

![The Permission tester for a test user in Regional marketing and EMEA and an EMEA template, with the result Allowed](t2-08.png){.screenshot-full}

## Step 9: Check the result

1. Sign in as the test user, in a private browser window.
2. On the campaigns page, check that you see the EMEA templates and the shared templates, but no Americas or APAC templates.
3. Create a project from an EMEA template, and download it.
4. In the **Admin Console**, move the test user from **EMEA** to **APAC**.
5. Sign in again as the test user. The APAC templates are shown now, and the EMEA templates are gone.

The project you created in step 3 stays visible to the test user. Users always keep access to what they created. See [Your own resources](/GraFx-Experience/admin/permission-groups/#your-own-resources).

## What you set up

| You did | Learn more |
|---|---|
| Split user groups into function groups and scope groups | [Plan your user groups](/GraFx-Experience/admin/users-and-groups/#plan-your-user-groups) |
| Sorted groups with user group types | [User group types](/GraFx-Experience/admin/users-and-groups/#user-group-types) |
| Labelled templates with a user group field | [Fields](/GraFx-Experience/concepts/fields/) |
| Limited a permission group with a field filter | [Scope](/GraFx-Experience/admin/permission-groups/#field-based-visibility) |
| Used weight to settle conflicts | [Weight](/GraFx-Experience/admin/permission-groups/#weight) |

## Next

Your organization now has two brands, staff who sign in with their work account, external agencies, and a print partner. Continue with [Permissions: Brands and partners](/GraFx-Experience/tutorials/brands-and-partners/).
