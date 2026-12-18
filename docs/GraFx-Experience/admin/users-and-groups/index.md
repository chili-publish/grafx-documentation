# Users & groups

Users are the people who sign in to your GraFx Experience portal. User groups collect users who share the same access: what a user can see and do is the sum of the permissions of every group they belong to. For how roles and groups work together, see [Roles & permissions](/GraFx-Experience/overview/roles-permissions/).

You manage both under **Admin Console** > **Users and groups**.

## Plan your user groups

Permissions are always set on user groups, never on individual users, so plan your groups before you invite people. A user group does one of two jobs:

| Job | What the group decides | Example groups |
|---|---|---|
| **Function group** | What its members may do, through a [permission group](/GraFx-Experience/admin/permission-groups/) | Internal marketing, Creative hub, Resellers |
| **Scope group** | Which items its members work on, through a user group field on templates and projects | EMEA, Americas, Business unit 1 |

Give each user one function group, plus the scope groups they work in. Start simple, and add groups as usage grows. Use a [user group type](#user-group-types) per job, so the two kinds stay apart when you invite users. For a worked example, see [Permission groups](/GraFx-Experience/admin/permission-groups/#example-setup).

Every user is always a member of **All users**. This group can't be removed.

## All users

**Admin Console** > **Users and groups** > **All users** lists everyone in your portal:

| Column | What it shows |
|---|---|
| **Email** | Initials, display name, and email address, with an **SSO** badge for users who sign in through [Single Sign-On](/GraFx-Experience/admin/single-sign-on/) |
| **Role** | **User**, **Admin**, or **Account Owner** |
| **Status** | Active or suspended |
| **Last seen** | When the user last used the portal |

Search by name or email, or filter by **Role** or **Status**. Click a row to open the user's profile, or use the **...** menu to **Edit** or **Delete** the user.

## Invite users

1. Go to **All users** and click **Invite**.
2. Enter one or more email addresses, separated by commas. You can paste up to 100 addresses at once, for example from a CSV file.
3. Click **Select role**.
4. Choose **User** or **Admin**, then click **Add groups**.
5. Select the user groups the new users join, then click **Send invite**.

Everyone in one invitation gets the same role and groups. The email address is also the username. Matching is case-insensitive, so `Name@Company.com` and `name@company.com` are the same address.

Admins can edit every page and space, whatever their groups. You can still give them groups to set the navigation they see by default.

Invited users receive an email with your portal's branding and a link to accept the invitation and create their account.

## Invited users

**Admin Console** > **Users and groups** > **Invited users** lists the invitations that haven't been accepted yet, with their **Email**, **Role**, **Invited on** date, and **Status**. Search by email or filter by **Status**.

Click an invitation to open the invited user's profile. Its status shows whether the invitation is still pending or has expired, for example **Invite expired**. From there you can:

- Change the **Role** to **User** or **Admin**. **Account Owner** can't be given to an invited user
- Change the groups with **Add or remove groups**, then click **Save**
- **Resend invitation** or **Revoke invitation** from the menu in the profile header

**Resend invitation** and **Revoke invitation** are also in the **...** menu of each row.

When a user accepts, they move to **All users** with the role and groups of the invitation at that moment.

## Manage a user

Open a user from **All users** to see their profile: status, the date they joined, and when they were last seen.

| Setting | What you can do |
|---|---|
| **Status** | Set **Active user** or **Suspended user**. A suspended user can't sign in until you make the account active again |
| **Role** | Choose **User**, **Admin**, or **Account Owner**. There is exactly one Account Owner per portal |
| **Assigned groups** | See every group the user belongs to, and change them with **Add or remove groups** |
| **Fields** | Set the values of the fields that are used on users. See [Capture information about users](/GraFx-Experience/guides/manage-fields/#capture-information-about-users) |

To remove a user permanently, click the delete icon next to the status.

## User groups

**Admin Console** > **Users and groups** > **User groups** lists every group with its **Name**, **Description**, **User group type**, number of **Members**, who created it and when, and its **Redirect** page.

Keep the number of groups as small as you can. Fewer groups are easier to manage.

### Create a user group

Click **Create** and fill in:

| Field | Description |
|---|---|
| **Group name** | Only admins and the Account Owner see it. Translate it for other places with [Translations](/GraFx-Experience/admin/translations/#translate-labels) |
| **Description** | Optional, to remember what the group is for |
| **User group type** | A category for related groups. See [User group types](#user-group-types) |
| **Redirect on login** | The page members land on after signing in |

!!! note "Redirects and multiple groups"
    When a user belongs to several groups, no redirect is applied.

### Manage group members

Click a group to open its member list. From there you can:

- Click **Add users** to add members
- Search by name or email, or filter by **Role** or **Status**
- Select several members for bulk actions
- Use the **...** menu on a row to **Edit** the user or **Remove from group**

Removing a user from a group takes away the access that group gives. The user keeps their account and their other groups.

### User group types

User group types sort your groups into categories, such as **Internal**, **Customers**, **Partners**, **Printers**, **Template access**, or **Country**. A clear naming convention helps admins pick the right groups when they invite or manage users.

Define the types in **Admin Console** > **Settings** > **Advanced**, under **Types**. Click **Add row** to add a type, or the delete icon to remove one, then **Save changes**. You can only delete a type that no group uses.

## Email domain mapping

Email domain mapping adds users to groups based on their email domain, every time they sign in. Use it when your identity provider has only a few groups, but you need finer groups in GraFx Experience.

Set the rules in **Admin Console** > **Users and groups** > **Email domain mapping**. Users keep the groups they get through [Single Sign-On](/GraFx-Experience/admin/single-sign-on/) and also get every group that matches their domain.

!!! example "One partner group in the IdP, one group per partner in GraFx Experience"
    All partner users are in one group in your directory, `portal_partner`. SSO maps it to the **Partner** user group. You also create **Partner A** and **Partner B**, and map the domains `partnera.com` and `partnerb.com` to them.

    | Email address | Groups after login |
    |---|---|
    | `user@anypartner.com` | Partner |
    | `user.one@partnera.com` | Partner, Partner A |
    | `user.two@partnerb.com` | Partner, Partner B |

    Every partner shares what **Partner** gives. Users from Partner A or Partner B also get what their own group gives.
