# How extensions work

This page explains how an extension works. For what extensions add to CHILI GraFx, and how native and custom extensions differ, see [Extensions](/GraFx-Experience/concepts/extensions/).

## What an extension is

An extension is a web app that adds a capability to GraFx Experience. Every extension is built on the GraFx Extension Framework, which sets three things for it:

- **Where it plugs in**: a space in the portal, the **Admin Console**, or production output
- **What it can access**: the parts of the platform API it may use
- **How it connects**: how its pages get a token, and how it signs in to an external service

The app is hosted outside GraFx Experience, at its own HTTPS address. GraFx Experience loads it in an iframe on the pages the extension adds. An extension works with GraFx Experience through the Extension SDK and the platform API, so it adds to the platform without changing its core.

## The parts of an extension

Every extension is registered on your installation, under **Admin Console** > **Extensions** > **Installed**. The registration tells GraFx Experience what the app is and what it may do:

| Part | What it sets |
|---|---|
| **Extension key and name** | A unique identifier, and the name admins and users see |
| **Capabilities** | Where the extension plugs in. See [Where an extension plugs in](#where-an-extension-plugs-in) |
| **API permissions** | Which platform data the extension can read or change, such as users, projects, or assets |
| **Authentication** | Whether its pages receive a token, and how it signs in to an external service |
| **Base URL and pages** | The HTTPS address of the app, and the page paths it serves |
| **Active** | Whether the extension is on |

Native extensions, such as Plainly, are added to your installation through your license. For a custom extension, you create the registration yourself. See [Create a local extension](/GraFx-Developers/grafx-experience/create-local-extension/).

## Where an extension plugs in

An extension's capabilities set where it plugs in. An extension can have more than one.

| Capability | What it adds |
|---|---|
| **Experience pages** | Pages in a space in the portal |
| **Admin Console pages** | Pages in the **Admin Console** |
| **Production output handler** | Production output, created by the extension's own service |

An extension with experience pages adds its own page type to the page editor, named **{Extension name} page**. Admins add that page to a space like any other page, but they configure it rather than build it from page components: **Configure** opens the extension's settings for that page, and the platform stores them per page. See [Extension pages](/GraFx-Experience/admin/extensions/#extension-pages).

## How an extension runs

When a user opens an extension page:

1. GraFx Experience loads the app from its **Base URL** in an iframe, and passes along the portal's address.
2. The app connects to the portal through the Extension SDK. This handshake gives the app its context: the signed-in user, the installation, the space and page it is on, and the portal's design tokens.
3. If **SDK authentication** is on, the app also receives a token: a short-lived JSON Web Token (JWT) that lets it act for the signed-in user.
4. The app calls the platform API with that token. Its calls are limited to the extension's API permissions.
5. When the user moves around in the app, the app tells the portal, so the navigation stays in step.

## What keeps an extension secure

- **Limited access.** An extension only gets the API permissions selected for it, never full access.
- **Extension permissions, not user permissions.** API permissions apply to the extension. A user's [roles and group permissions](/GraFx-Experience/overview/roles-permissions/) are set separately.
- **Short-lived tokens.** A token expires quickly. The SDK can refresh it while the page is open.
- **Checked messages.** The SDK only accepts messages from the portal's own address.
- **Separate from the core.** The app runs in its own frame, from its own address. It can't change GraFx Experience itself.

## Build an extension

Building an extension is close to building a web app:

1. Create a local extension in the **Admin Console**, with its permissions and capabilities.
2. Build the app with the Extension SDK.
3. Host the app over HTTPS, and enter its address as the **Base URL**.
4. Turn on **Active**, and add the extension's page to a space.

!!! info "You choose where your extension runs"
    You host the extension app yourself, or your customer or a third party hosts it. For now, CHILI GraFx does not host extension apps. See [Hosting your extension](/GraFx-Developers/grafx-experience/overview/#hosting-your-extension).

New to extensions? Start with the [Hello world tutorial](/GraFx-Developers/grafx-experience/hello-world/), or see [Extend GraFx Experience](/GraFx-Developers/grafx-experience/overview/) in the Developer Center.

## Extensions in this section

| Extension | What it adds |
|---|---|
| [Plainly](/GraFx-Experience/extensions/plainly/) | Personalized video from Adobe After Effects templates |

To manage the extensions installed on your portal, see [Manage extensions](/GraFx-Experience/admin/extensions/).
