# What extensions are

An extension is a web app that adds a capability to GraFx Experience. Every extension is built on the GraFx Extension Framework, which sets three things for it:

- **Where it plugs in**: a space in the portal, the **Admin Console**, or production output
- **What it can access**: the parts of the platform API it may use
- **How it connects**: how its pages get a token, and how it signs in to an external service

The app is hosted outside GraFx Experience, at its own HTTPS address. GraFx Experience loads it in an iframe on the pages the extension adds, and the app works with the platform through the Extension SDK and the platform API. So an extension adds to GraFx Experience without changing its core.

!!! info "You choose where your extension runs"
    You host the extension app yourself, or your customer or a third party hosts it. For now, CHILI GraFx does not host extension apps. See [Hosting your extension](/GraFx-Developers/grafx-experience/overview/#hosting-your-extension).

For the parts of an extension, where it plugs in, and how native and custom extensions differ, see [Extensions](/GraFx-Experience/concepts/extensions/).
