# Connector Hub

## Introduction

The Connector Hub is the central repository where you can find connectors to install into your environment.

## Overview of Installed Connectors

As an Environment Admin, navigate to:

My Environments > [Your Environment] > Settings > Connectors

![The My environments list filtered to 101, with an arrow pointing at the Settings button](ch01.png){.screenshot-full}

Select the tab **Connectors**.

![The environment settings tabs Integrations, Output tasks and Connectors, with Connectors active](ch02.png){.screenshot-full}

Here, you will see an overview of the installed connectors.

![The Connectors list with the default GraFx Media connector, next to the Add connector button](ch03.png){.screenshot-full}

## Add a Connector

Navigate to the list of installed connectors (see above) and click **+ Add connector**.

A modal opens with the list of available connectors.

![The Add connector modal listing Acquia DAM, Canto, Google Sheets and Sitecore Content Hub with their builders](ch07.png){.screenshot-full}

Select the connector you want to deploy or install in your environment.

Each connector in the list displays who built it—either **CHILI publish** or a **third-party partner**. 

This is indicated by the "By" field. For more details, see the [Types of Connectors](/GraFx-Studio/concepts/connectors/#types-of-connectors).

### Connector Categories

- **Media Connectors**: These allow you to integrate external DAM systems or other media repositories (e.g. Dynamic Asset Providers), directly into your template.
- **Data Connectors**: These connectors allow access to external Data sources (e.g. Google Sheets, SalesForce).

Select the connector you want to deploy or install in your environment.

For detailed configuration parameters, continue on the relevant connector page in the documentation (see left navigation).

GraFx Studio > Connectors > **Select connector**

## Activate / Deactivate a Connector

To activate or deactivate an installed connector, click the slider in the overview.

- **Available**: The connector is available in the **Template Designer Workspace (TD Workspace)**.
- **Not Available**: The connector is in the 'not available' state, which is the default status.

### Connector Availability Details

If a connector was available in the past but has been set to 'not available' again:

- The connector remains functionally active in both the **Workspace (WRS)** and the **End User Interface (EU Interface)**. This means that existing templates using the connector will not break.
- However, you cannot add a new variable with the connector when it is set to 'not available'.
- You can still update existing variables that use the connector.

![The Available column of the same Connectors list, with the GraFx Media toggle switched off](ch03.png){.screenshot-full}

## Set a Default Connector

Each media connector type can have one default connector. The default is used automatically in the Template Designer Workspace unless a template specifies otherwise.

To set a connector as default, open the **three-dot menu** next to the connector in the list and select **Set as default**. The option is disabled if the connector is already the default.

This works for every media connector, including the built-in GraFx Media connector — so you can always switch back to GraFx Media as the default.

![The three-dot menu beside an available connector, offering Set as default](ch08.png){.screenshot}

## Allowed Domains

The allowed domains of a connector are the addresses that it can use. They apply to connectors with a login, to uploads, and to every data connector that supplies the data of an output. Add one entry for each address, without `https://`.

How you change them depends on the connector:

- **For a connector that you can edit in the environment settings:** open the connector, go to the **Configuration** tab, and update **Allowed domain** under **Proxy settings**. Then click **Save**.
- **For a custom connector that you published with the Connector CLI:** you can't edit it there. [Publish it again](/GraFx-Developers/connectors/media-connector/build-a-simple-media-connector/) with the same `--connectorId` and the complete list in `--proxyOption.allowedDomains`.

| Entry | What it allows |
|---|---|
| `dam.example.com` | Only this address |
| `*.example.com` | All subdomains, such as `dam.example.com`, but not `example.com` itself |
| `*` | Every external address. Use exact addresses instead when you can |

An empty entry, or another form such as `*example.com` or `api.*.com`, allows nothing. To allow both `example.com` and its subdomains, enter `example.com` and `*.example.com`.

### Redirects

Some systems send a request on to another address, for example to a storage or CDN address. GraFx follows the redirect when the new address is also in the allowed domains.

- GraFx follows up to 5 redirects in a row, and only for requests that read data.
- A redirect from `https` to `http` is not followed. Enter the final `https` address in the connector. If there is no `https` address, ask the owner of the external system to provide one.
- GraFx doesn't send the login of the connector to a different address. If the new address needs the login, enter that address in the connector.

### Other GraFx Environments

A connector can only use the GraFx environment that it belongs to, also when `*` is allowed.

### Error Messages

| Message | What to do |
|---|---|
| "The requested domain is not allowed for this connector." | Add the exact address that the connector calls |
| "The external server redirected to a domain that is not allowed for this connector." | Ask the owner of the external system which address it redirects to, and add that address |
| "The external server answered with a redirect that is not supported." | Enter the final `https` address in the connector |
| "The external server answered with more than 5 redirects." | Enter an address that is closer to the final one |

## Connector Version Updates

When a new version of an installed connector is available, a notification badge appears on the connector in both the connector list and the connector settings. This lets you see at a glance which connectors have an update ready without checking each one individually.

## Create a Custom Connector

See the Developer Documentation for detailed instructions on how to [build your custom connector](/GraFx-Developers/connectors/media-connector/build-a-simple-media-connector/).

## List of Available Connectors

See **Connectors** in the left navigation menu.