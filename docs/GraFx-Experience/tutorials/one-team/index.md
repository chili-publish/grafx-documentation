# Tutorial 1: One team, one brand

This is the first of three tutorials about setting up users and access. You set up the simplest portal: one brand, one internal team, and one space. Everyone sees every template and can create projects.

| Level | Tutorial |
|---|---|
| **1** | **One team, one brand** (this tutorial) |
| 2 | [Teams per region](/GraFx-Experience/tutorials/teams-per-region/) |
| 3 | [Brands and partners](/GraFx-Experience/tutorials/brands-and-partners/) |

## The scenario

Your marketing team of twelve people creates campaign material for one brand. Two of them also manage the portal.

| Who | What they do | Role |
|---|---|---|
| Marketing team | Browse templates, create projects, download output | **User** |
| Portal admins | Build pages, manage users, and configure templates | **Admin** |

**What you set up:**

- One space that everyone can open
- One user group, **Marketing**, which every team member joins
- Invitations for the team, a second admin, and a test user
- No permission groups, so everyone can do everything with templates and projects

## Before you start

- You have the **Admin** or **Account Owner** role.
- GraFx Experience is connected to CHILI GraFx, and at least one template is active and published. See [Configure a Design System](/GraFx-Experience/guides/configure-design-system/).
- You have a second email address for a test user. You can't sign in as another user, so you check the result with a test account.

## Step 1: Open the space to everyone

1. Go to **Admin Console** > **Spaces**.
2. Click the **edit** button of your space.
3. Under **Access**, select **All users**.
4. Click **Save**.

!!! abstract "Screenshot to add: `t1-01.png`"
    The edit form of the space, with **All users** selected under **Access**.

Every user is a member of **All users**, so everyone can open this space. With only one space, users skip the launchpad and go straight to it. See [Spaces](/GraFx-Experience/admin/spaces/).

## Step 2: Create the Marketing user group

Permissions always go to user groups, never to individual users. Even with one team, a named group helps: it sends members to the right page after they sign in, and it is the starting point when your setup grows in [tutorial 2](/GraFx-Experience/tutorials/teams-per-region/).

**Marketing** is a function group: it says what its members do. You don't need scope groups yet, because everyone works on the same templates. See [Plan your user groups](/GraFx-Experience/admin/users-and-groups/#plan-your-user-groups).

1. Go to **Admin Console** > **Users and groups** > **User groups**.
2. Click **Create**.
3. Fill in:

    | Field | Value |
    |---|---|
    | **Group name** | Marketing |
    | **Description** | Marketing team, works on all templates |
    | **Redirect on login** | Your campaigns page |

4. Save the group.

!!! abstract "Screenshot to add: `t1-02.png`"
    The **Create** form of a user group, filled in for **Marketing**, with the campaigns page selected under **Redirect on login**.

## Step 3: Invite the team

Everyone in one invitation gets the same role and groups. Send one invitation for the team, then one for the admin.

1. Go to **Admin Console** > **Users and groups** > **All users** and click **Invite**.
2. Paste the email addresses of the team, separated by commas. Add your test address too.
3. Select the **Language** of the invitation email, then click **Select role**.
4. Choose **User**, then click **Add groups**.
5. Select **Marketing**, then click **Send invite**.

!!! abstract "Screenshot to add: `t1-03.png`"
    The **Invite** dialog with several email addresses entered and the **Language** selected.

!!! abstract "Screenshot to add: `t1-04.png`"
    The **Add groups** step of the invitation, with **Marketing** selected and the **Send invite** button.

Now invite the second admin:

1. Click **Invite** again and enter the admin's email address.
2. Choose **Admin**, and select **Marketing**.
3. Click **Send invite**.

Admins can edit every page and space, whatever their groups. The **Marketing** group only sets the page they land on after they sign in.

## Step 4: Follow up on the invitations

1. Go to **Admin Console** > **Users and groups** > **Invited users**.
2. Check the **Status** of each invitation: **Invitation pending** or **Invitation expired**.
3. For an expired invitation, open the **...** menu of its row and click **Resend invitation**.

!!! abstract "Screenshot to add: `t1-05.png`"
    The **Invited users** list, with the **...** menu of a row open on **Resend invitation**.

When a user accepts, they move to **All users** with the role and groups of the invitation. See [Invited users](/GraFx-Experience/admin/users-and-groups/#invited-users).

## Step 5: Leave permission groups empty

As long as you haven't created any permission groups, everyone can do everything with templates, projects, production channels, and production outputs. For one team that works on every template, that is what you want.

1. Go to **Admin Console** > **Settings** > **Permissions**.
2. Check that the list is empty.

!!! abstract "Screenshot to add: `t1-06.png`"
    The empty list of permission groups.

!!! warning "The first permission group starts restricting"
    As soon as you create a permission group, permission groups start restricting access. Create them only when you need different access for different groups, as in [tutorial 2](/GraFx-Experience/tutorials/teams-per-region/).

## Step 6: Check the result

1. In a private browser window, open the invitation email of your test address and create the account.
2. Sign in. Check that you land on the campaigns page.
3. Check that every active template is shown, then create a project and download it.

!!! abstract "Screenshot to add: `t1-07.png`"
    The campaigns page as the test user sees it, with all active templates.

Back in the **Admin Console**, open the test user in **All users**. Check that their **Role** is **User**, and that **Assigned groups** shows **Marketing**.

## What you set up

| You did | Learn more |
|---|---|
| Opened a space to **All users** | [Spaces](/GraFx-Experience/admin/spaces/) |
| Created a function group with a redirect | [Create a user group](/GraFx-Experience/admin/users-and-groups/#create-a-user-group) |
| Invited users with a role and a group | [Invite users](/GraFx-Experience/admin/users-and-groups/#invite-users) |
| Kept access open by leaving permission groups empty | [Permission groups](/GraFx-Experience/admin/permission-groups/) |

## Next

Your brand grows into several regions, and each region should only work on its own templates and projects. Continue with [Tutorial 2: Teams per region](/GraFx-Experience/tutorials/teams-per-region/).
