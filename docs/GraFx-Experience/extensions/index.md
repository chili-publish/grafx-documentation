# What extensions are

An extension is a web app that adds a capability to GraFx Experience. Every extension is built on the GraFx Extension Framework, which sets three things for it:

- **Where it plugs in**: a space in the portal, the **Admin Console**, or production output
- **What it can access**: the parts of the platform API it may use
- **How it connects**: how its pages get a token, and how it signs in to an external service

The app is hosted outside GraFx Experience, at its own HTTPS address. GraFx Experience loads it in an iframe on the pages the extension adds, and the app works with the platform through the Extension SDK and the platform API. So an extension adds to GraFx Experience without changing its core.

!!! info "You choose where your extension runs"
    You host the extension app yourself, or your customer or a third party hosts it. For now, CHILI GraFx does not host extension apps. See [Hosting your extension](/GraFx-Developers/grafx-experience/overview/#hosting-your-extension).

## The parts of an extension

Every extension is registered on your installation, under **Admin Console** > **Extensions** > **Installed**. The registration tells GraFx Experience what the app is and what it may do:

| Part | What it sets |
|---|---|
| **Extension key and name** | A unique identifier, and the name admins and users see |
| **Capabilities** | Where the extension plugs in. See [Where an extension plugs in](#where-an-extension-plugs-in) |
| **API permissions** | Which platform data the extension can read or change, such as users, projects, or assets. They apply to the extension, not to the user |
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

An extension with experience pages adds its own page type to the page editor, named **{Extension name} page**. Admins configure that page rather than build it from page components. See [Extension pages](/GraFx-Experience/admin/extensions/#extension-pages).

## Learn more

- What extensions add to CHILI GraFx, and how native and custom extensions differ: [Extensions](/GraFx-Experience/concepts/extensions/)
- How to build one: [Extend GraFx Experience](/GraFx-Developers/grafx-experience/overview/) in the Developer Center
- How to manage the extensions on your portal: [Manage extensions](/GraFx-Experience/admin/extensions/)

## Extensions in this section

| Extension | What it adds |
|---|---|
| [Plainly](/GraFx-Experience/extensions/plainly/) | Personalized video from Adobe After Effects templates |
