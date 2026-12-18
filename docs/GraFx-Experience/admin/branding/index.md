# Branding & login

Tenant admins control how the portal looks before and after users log in: the logo in the main navigation, the icon in the browser tab, the images on the login page, and the visuals of each space.

## Default look

New tenants start with the look of CHILI GraFx: the same primary color, font and corner rounding. Buttons, inputs and checkboxes have slightly rounded corners, and **Roundness** is set to **A bit rounded**. Tenants that already changed their color, font or rounding keep their own settings.

On portals with a light theme, the GraFx components (content store, projects, order history, print partner dashboard, checkout and production output details) show their filters, lists and pagination in white panels, as in CHILI GraFx. This keeps them readable on page backgrounds that are not white.

## Where branding images are set

| Image | Where to set it | Where it appears |
|---|---|---|
| Tenant logo | **Admin Console → General settings** | Main navigation, when the active space has no logo of its own |
| Tenant favicon | **Admin Console → General settings** | Browser tab |
| Login page background images | **Admin Console → Login appearance** | Login page — several images can be added and are rotated |
| Space logo | **Admin Console → Spaces → create / edit** | Main navigation, spaces list, and launchpad cards for that space |
| Space favicon | **Admin Console → Spaces → create / edit** | Browser tab while the user is in that space. Enable **Use logo as favicon** to reuse the space logo |
| Layouts page image | Page settings of the Layouts page | Cover image of the Layouts page |

The main navigation has no separate logo upload: it shows the space logo if one is set, and the tenant logo otherwise.

During onboarding of a new tenant, the logo entered in the branding step is applied to every space, so the portal is branded from the first login.

## Where the images are stored

All branding images are selected from your local device. Where they are stored depends on how your tenant was set up:

- **Tenants with the legacy Assets module** keep working as before: space images, Layouts page images and file settings are stored in Assets; tenant logo, favicon and login images are stored in GraFx Experience.
- **New GraFx tenants without Assets** upload every branding image to **GraFx Media** in the connected CHILI GraFx environment, through the environment's default media connector. GraFx Experience keeps a copy for display, so the portal does not depend on the connector at render time.

For images uploaded to GraFx Media, replacing or removing a branding image only clears the reference in GraFx Experience. The file in GraFx Media is never deleted, so it stays available to other pages or templates that use it. Images stored in Assets or in GraFx Experience keep their existing behavior when they are replaced or removed.

## Image requirements

- Images only. Videos and other file types are not accepted for branding.
- Favicons uploaded to GraFx Media must be **PNG** and no larger than **250 KB**. A file that does not meet these rules is rejected before upload, and the previous favicon stays in place.
- Favicons stored in Assets accept `.ico`, `.svg` and `.png`, with the same 250 KB limit.
- Logos, favicons and login images are displayed at their stored resolution. Upload them at the size you want them shown.

## Images in CMS pages

Images placed in pages — inline images, card images, banner and slider backgrounds — are picked through the CMS image picker. On tenants without Assets, the picker browses the default media connector of your CHILI GraFx environment and can upload new images to GraFx Media. Images on pages are automatically resized for the container they appear in and delivered as WebP, so pages stay fast; SVG and GIF files are served as-is.

The resized copies are only used for pages. GraFx Studio and output generation always use the original, high-resolution asset.

## General settings

**Admin Console** > **Settings** > **General** holds your organization details and the default branding of the portal. These settings apply to every space.

| Setting | Description |
|---|---|
| **Name** | Your organization name, as shown in the Admin Console |
| **Website address** | The URL of your portal |
| **Logo** | The tenant logo. See [Where branding images are set](#where-branding-images-are-set) |
| **Favicon** | The tenant favicon. See [Image requirements](#image-requirements) |
| **Primary color** | Default primary color of page components |
| **Typography** | Default font family |
| **Roundness** | Default corner rounding of page components, for example **A bit rounded** |
| **Adobe Fonts web project ID** and **Adobe Fonts API token** | Connect an Adobe Fonts project to use its fonts |

The color, font, and rounding set here are defaults. You can change them per page component and per space with **Edit components**. See [Page components](/GraFx-Experience/admin/page-components/#style-page-components-per-space).

Click **Save changes** to apply.

## Login page settings

The login page settings set what users see before they sign in.

| Setting | Description |
|---|---|
| **Title text** | The headline of the login page |
| **Additional message** | Extra text below the title, such as contact details or a link to your website |
| **Login button** | The label of the main login button, for example **Login with email** |
| **Images** | The images next to the login form. A random one shows on each visit. Accepts `.png`, `.jpg`, `.jpeg`, `.svg`, and `.gif` files up to 5 MB |

The title and additional message can be translated. See [Translations](/GraFx-Experience/admin/translations/#translate-labels).

### Login options

Choose which ways to sign in appear on the login page:

| Option | What it shows |
|---|---|
| **Show available SSO Login options** | The Single Sign-On providers set up for your portal. See [Single Sign-On](/GraFx-Experience/admin/single-sign-on/) |
| Email login option | Sign-in with email address and password |
| **Show Google Login option** | Sign-in with Google |

### Let people request access

Turn on **Registration flow** to add a link on the login page where people can request access:

| Field | Description |
|---|---|
| **Label** | The link text, for example **Click here to request access** |
| **URL** | The address of your registration form |

To handle requests:

1. Build a registration form with a tool such as Google Forms, Microsoft Forms, HubSpot Forms, or Retool.
2. Have the form send an email to an approver for each request.
3. In that email, or in the sheet that stores the responses, build a link that opens the invitation in the Admin Console with the email addresses and user groups already filled in.

The link uses this structure:

```
[tenant-domain]/en-US/ac/users?userEmails=[emails]&userGroups=[group-ids]
```

| Parameter | Format | Description |
|---|---|---|
| `userEmails` | Comma-separated email addresses | The addresses from the form |
| `userGroups` | Comma-separated user group IDs | The user groups to give the new users |

To find a user group's ID, open the group in **Admin Console** > **Users and groups** > **User groups**. The ID is in the browser's address bar.

For example:

```
https://[tenant-domain]/en-US/ac/users?userEmails=user1@example.com,user2@example.com&userGroups=e9104da2-d021-11eb-b8bc-0242ac130003,e2e77724-fc40-11ec-a1cc-d685ef0fe8f0
```

The approver opens the link and sends the invitation. See [Invite users](/GraFx-Experience/admin/users-and-groups/#invite-users).
