# Roles & Permissions in GraFx Experience

This page explains how roles and permissions work in **GraFx Experience**, who can do what, and how user authentication works including support for federated identity.

## Core concepts

Permissions are *not* assigned to individual users. They are determined by:

- A user’s **global role**

- The **groups** the user belongs to

A user’s effective permissions are the *sum* of the permissions granted to those groups.

## Global user roles

Global roles control broad access to the platform:

- **User** — Can log in and access Experience features based on group permissions.
- **Admin** (tenant admin) — Can build pages in the page editor, and use the **Admin Console** to manage settings, extensions, users, groups, and permissions. Admins can invite users.
- **Account Owner** — Has full control of the GraFx Experience application, including all configuration and user management. There is exactly one Account Owner per portal. This role is not necessarily tied to license or billing responsibility.

Being an Admin or Account Owner does not automatically grant access to specific assets or workflows — group permissions determine visibility and actions.

There is no way to sign in as another user to check what they see. To change someone's access, change their groups. For templates, projects, and output, use **Test permissions**. See [Permission groups](/GraFx-Experience/admin/permission-groups/).

## Permission groups

Groups define which specific features and content a user can access:

- Every user is a member of **All users**. This group can't be removed.
- Groups encapsulate permissions such as:
  - Access to specific Design Systems
  - Ability to create or edit documents
  - Ability to export or publish assets
  - Access to media or upload capabilities
- Users can be in *multiple groups*; permissions are additive.

Permissions work in layers:

| Layer | What it controls | Where to set it |
|---|---|---|
| **Space access** | Which spaces a group can open | [Spaces](/GraFx-Experience/admin/spaces/) |
| **Page and folder access** | Which pages a group sees. Pages inside a folder inherit its access, and a page in a folder the user can't see is never shown | [Visibility & access](/GraFx-Experience/admin/page-visibility/) |
| **Permission groups** | What a group can do with templates, projects, production channels, and production outputs, and on which items | [Permission groups](/GraFx-Experience/admin/permission-groups/) |

Within permission groups, a user group does one of two jobs. A **function group** decides what its members may do. A **scope group** decides which items that applies to, through a user group field on templates and projects. Access is function × scope. See [How permission groups work](/GraFx-Experience/admin/permission-groups/#how-it-works).

Because extensions appear on pages, page access also decides whether users see an extension. Keep page access and permission groups aligned.

To create groups and assign users, see [Users & groups](/GraFx-Experience/admin/users-and-groups/). Users can also get groups automatically from their email domain. See [Email domain mapping](/GraFx-Experience/admin/users-and-groups/#email-domain-mapping).

## What users see and do

Permissions determine:
- Which Design Systems and templates a user can see
- Whether they can create, edit, or export assets
- What categories of media or brand resources they can access
- Which workflows are available to them

A user with no group membership cannot perform any actions.

## Authentication and identity

### Local user accounts

- Managed within the platform.
- Admins invite users and assign roles and groups.
- Users sign in with a platform password.

### Single Sign-On (SSO)

- Supported via federated identity providers.
- When enabled, the identity provider passes group information at login.
- Group membership from the identity provider determines access and permissions.
- Admins can map one or more claims from the identity provider (SAML or OpenID Connect) to user groups. Each claim has its own mapping of claim values to user groups.
- At every login, all mapped claims are evaluated. The user receives every matching user group, together with the default SSO groups.
- This method centralizes identity and simplifies user provisioning.

To set up SSO and map claims, see [Single Sign-On (SSO)](/GraFx-Experience/admin/single-sign-on/).

## Assigning roles & groups

- Only Admins and Account Owners can assign roles and groups.
- Users are added to environments and groups in a controlled fashion.
- A user’s effective permissions result from their group memberships.

## Summary

Roles give *broad platform access*:
- **User** can sign in and use the Experience app.
- **Admin** can configure system and manage access.
- **Account Owner** has full application control.

Groups give *specific operational permissions*:
- Groups determine what users can see and do on a detailed level.
- Users may belong to multiple groups.
- With SSO, group membership can come from your identity provider.