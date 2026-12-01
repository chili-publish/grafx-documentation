# Single Sign-On (SSO)

With Single Sign-On (SSO), users sign in to GraFx Experience with their corporate identity. Your identity provider (IdP), such as Microsoft Entra ID, Okta, or Ping, checks who they are, and GraFx Experience trusts that login. The groups a user has in your IdP decide which user groups they get in GraFx Experience.

SSO uses SAML 2.0 or OpenID Connect. It works with Entra ID, Okta, Ping, ForgeRock, ADFS, and other providers that follow these standards. Attribute names can differ per provider.

## Why use SSO

- Users sign in with their work account. There is no separate password to manage.
- Your IT team manages users in one place, your directory.
- Access is removed centrally when someone leaves your organization.
- Group membership, and so permissions, follow your directory on every login.

## How it works

SSO covers two things:

| Layer | What it decides |
|---|---|
| **Authentication** | Whether a user can sign in at all, usually because they are in the right group in your directory |
| **Authorization** | What they can do after they sign in, through the user groups mapped from your IdP |

At sign-in:

1. The user enters their work email address on the login page.
2. When the email domain is set up for SSO, GraFx Experience sends the user to your IdP.
3. Your IdP signs the user in and returns their profile and group claims, and role claims if you use them.
4. GraFx Experience creates or updates the user and applies the user groups that match the claims.

This happens at every login, so group membership stays in line with your directory.

## Set up SSO

SSO is part of your license, and CHILI publish enables the **Single Sign-On** extension on your portal. Setup is a joint project between CHILI publish, your IT team, and your GraFx Experience admins.

### 1. Prepare

Agree with your CHILI publish contact and your IT team on:

- Which identity provider you use
- Which email domains must sign in through SSO. Every domain in the flow must be registered during setup
- Who in IT configures the IdP and returns its details
- Which user groups you will use in GraFx Experience. The values in your IdP must match the mapping you set up later. See [Roles & permissions](/GraFx-Experience/overview/roles-permissions/)

### 2. CHILI publish connects your IdP

CHILI publish configures your identity provider on the platform side and sends your IT team the connection details. For SAML:

| Item | Purpose |
|---|---|
| **Metadata URL** | Configuration of GraFx Experience as an application in your IdP |
| **Callback URL** (ACS) | Where your IdP sends the response after a login |
| **Issuer** (Entity ID) | Identifies GraFx Experience in the SAML trust |

### 3. Your IT team configures the IdP

IT sets up the application in your directory and sends back:

- The **metadata file** (XML), including the signing certificate, and the IdP endpoint if it isn't in the metadata
- The **Issuer** value of your IdP, if users also start the login from your IdP, for example from a *My Apps* portal (IdP-initiated SSO)
- The exact **group values** your IdP sends, so admins can map them

Each user in the response needs these attributes:

| Attribute | Purpose |
|---|---|
| **Email address** | The username in GraFx Experience |
| **First name** | User profile |
| **Last name** | User profile |
| **User groups** | Mapped to user groups in GraFx Experience |
| **User roles** | Only when role mapping through SSO is part of your license |

Where possible, use these claims. These are the usual URIs in Entra ID, and other IdPs may use other names:

| Claim | Typical URI (Entra ID) |
|---|---|
| Given name | `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname` |
| Surname | `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/surname` |
| Display name | `http://schemas.microsoft.com/identity/claims/displayname` |
| Email address | `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress` |
| User groups | `http://schemas.microsoft.com/ws/2008/06/identity/claims/groups` |
| User roles | `http://schemas.microsoft.com/ws/2008/06/identity/claims/role` |

CHILI publish then completes the connection. To test it, sign in with a corporate email address: you should see your IdP's login screen, then land in GraFx Experience.

### 4. Map claims to user groups

Admins map the claim values to user groups in the extension settings. See [Map claims to user groups](#map-claims-to-user-groups).

### 5. Test and go live

Sign in with a test user who is in every relevant group, and check that the user lands in the right user groups. SSO is ready when sign-in works and group membership matches your IdP.

## Map claims to user groups

1. Open **Admin Console** > **Extensions** > **Installed** > **Single Sign-On (SSO)**.
2. Select **Settings** in the side navigation.
3. Set up the mappings below.
4. Click **Save changes**.

### User group source

Each mapping links one value of a claim to a user group:

| Field | What to enter |
|---|---|
| **Claim name** | The attribute that carries group membership, often the groups claim URI |
| **Value** | The exact value your IdP sends, for example `experience_marketing` |
| **User group** | The user group in GraFx Experience, for example **Marketing** |

Click **Add mapping** for each value, and **Delete** to remove a row. You can map several claims, each with its own values. At login, GraFx Experience checks every mapped claim, and the user gets every matching user group.

!!! warning "Values must match exactly"
    **Claim name** and **Value** must match the response from your IdP character for character. If users don't get their groups, ask CHILI publish to check the claim names in the login logs.

### Default groups on SSO login

Click **Add default group** to give every SSO user a baseline set of user groups. These groups are added at every login, on top of the mapped groups.

### User role source

When role mapping through SSO is part of your license, map role values to roles the same way:

| Field | Example |
|---|---|
| **Claim name** | The role claim URI from your IdP |
| **Value** | For example `experience_admin` |
| **User role** | For example **Tenant admin** |

!!! note "Only with role mapping in your license"
    Leave **User role source** empty unless role mapping through SSO is part of your plan. Group mapping is enough for most portals.
