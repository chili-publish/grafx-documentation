# Extensions

Extensions add capabilities to GraFx Experience. They are built on the [GraFx Extension Framework](/GraFx-Developers/grafx-experience/overview/), and they add to the core of CHILI GraFx without ever changing it, whoever builds them.

## The core, and what extensions add

The core of CHILI GraFx covers brand execution itself: creating on-brand content, publishing it, and distributing it through your portal. Brand Kits, guidelines, and Design Systems enforce the brand rules up front, so approval rounds are rarely needed.

Extensions reach beyond the core, to the work around it:

| Area | What extensions add |
|---|---|
| **Plan and manage** | A connection to planning and workflow tools |
| **Create and publish** | More ways to create content, such as personalized video |
| **Channels** | More places to send content, such as advertising platforms, print, and in-store |
| **Measure** | A connection to analytics tools |

Each extension has its own page in the **Extensions** section. Today that is [Plainly](/GraFx-Experience/extensions/plainly/), for personalized video from Adobe After Effects templates.

## Native and custom extensions

| | Native extensions | Custom extensions |
|---|---|---|
| **What they are** | Part of the CHILI GraFx product | Built on the Extension Framework for one organization's needs. Not part of the product |
| **Built by** | CHILI publish, or a partner on behalf of CHILI publish | Customers, partners, or anyone else |
| **How you get them** | Added to your portal, free or as a paid add-on | You build them, or have them built |
| **Support** | Fully supported by CHILI publish | Not supported by CHILI publish |

Plainly is an example of a native extension. CHILI publish supports the platform that every extension runs on, but not the custom extensions themselves.

### Shared and local extensions

**Shared extensions** are built once and used by many installations. Native extensions are shared. They are added to your installation through your license.

**Local extensions** are built for your installation only, for needs specific to your organization, such as a link to an internal system or an internal tool. A local extension is never shared with other installations. To build one, see [Create a local extension](/GraFx-Developers/grafx-experience/create-local-extension/).

## What the Extension Framework provides

- **One central list.** Extensions are listed centrally, and each portal gets the ones it needs.
- **Secure access.** An extension only gets the access granted to it, never full access. Its API permissions are separate from the [roles and group permissions](/GraFx-Experience/overview/roles-permissions/) of users.
- **A place in the product.** An extension can add pages to the portal and to the **Admin Console**, or handle production output with its own service. See [Where an extension plugs in](#where-an-extension-plugs-in).
- **A developer kit.** Building an extension is close to building a web app.

See the [Extension Framework](/GraFx-Developers/grafx-experience/overview/) in the Developer Center.

## The parts of an extension

Technically, an extension is a web app that GraFx Experience loads on the pages it adds. See [What extensions are](/GraFx-Experience/extensions/).

Every extension is registered on your installation, under **Admin Console** > **Extensions** > **Installed**. The registration tells GraFx Experience what the app is and what it may do:

| Part | What it sets |
|---|---|
| **Extension key and name** | A unique identifier, and the name admins and users see |
| **Capabilities** | Where the extension plugs in. See [Where an extension plugs in](#where-an-extension-plugs-in) |
| **API permissions** | Which platform data the extension can read or change, such as users, projects, or assets. They apply to the extension, not to the user |
| **Authentication** | Whether its pages receive a token, and how it signs in to an external service |
| **Base URL and pages** | The HTTPS address of the app, and the page paths it serves |
| **Active** | Whether the extension is on |

Native extensions, such as Plainly, are registered through your license. A custom extension you register yourself, as a [local extension](/GraFx-Developers/grafx-experience/create-local-extension/).

## Where an extension plugs in

An extension's capabilities set where it plugs in. An extension can have more than one.

| Capability | What it adds |
|---|---|
| **Experience pages** | Pages in a space in the portal |
| **Admin Console pages** | Pages in the **Admin Console** |
| **Production output handler** | Production output, created by the extension's own service |

An extension with experience pages adds its own page type to the page editor, named **{Extension name} page**. Admins configure that page rather than build it from page components. See [Extension pages](/GraFx-Experience/admin/extensions/#extension-pages).

To manage the extensions installed on your portal, see [Manage extensions](/GraFx-Experience/admin/extensions/).
