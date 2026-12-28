---
title: "Service restoration guide: GraFx Studio connectors"
hide:
  - navigation
  - toc
---

# Service restoration guide: GraFx Studio connectors

[Start page](../index.md) · [GraFx Studio integrations](../studio-integrations/index.md) · **GraFx Studio connectors** · [GraFx Publisher](../publisher/index.md)

First, complete the **Prepare now** steps on the [start page](../index.md#prepare-now). Then do the **Prepare now** steps on this page. Do both as soon as possible. You can do the other steps when your environment is available.

For the current status, see the [service disruption page](/landing/service-disruption-2026/).

This page covers the connections from GraFx Studio to your external systems, such as a DAM (digital asset management) system, a PIM (product information management) system, or a data source. For the systems that connect to GraFx Studio, see [GraFx Studio integrations](../studio-integrations/index.md).

**On this page**

- [Prepare now](#prepare-now)
    - [Change your connector credentials in your external systems](#change-your-connector-credentials-in-your-external-systems)
    - If you use Acquia DAM, CSV, Google Sheets, Kadanza DAM, Lytho, Sitecore Content Hub, or a custom connector: [Revoke refresh tokens](#revoke-refresh-tokens-if-your-users-sign-in-themselves)
    - [Find your connector credentials](#find-your-connector-credentials)
    - [Check the allowed domains of your connectors](#check-the-allowed-domains-of-your-connectors)
    - If you restrict access by IP address: [Update your firewall or allowlist](#update-your-firewall-or-allowlist)
- [When your environment is available](#when-your-environment-is-available)
    - [Replace your connector credentials](#replace-your-connector-credentials)
- [Check that everything works](#check-that-everything-works)

<div id="page-filter"></div>

## Prepare now

### Change your connector credentials in your external systems

**Do this first.** You don't need to wait for your environment.

1. List the external systems that your connectors use, and ask the owner of each one the questions in [Find your connector credentials](#find-your-connector-credentials).
2. Create new credentials in each external system.
3. Store them securely. You will [enter them in GraFx](#replace-your-connector-credentials) when your environment is available.
4. Revoke the old credentials. If another system also uses them, update that system first.

### Revoke refresh tokens if your users sign in themselves

**Check this if you use any of these connectors:**

- Acquia DAM
- CSV
- Google Sheets
- Kadanza DAM
- Lytho
- Sitecore Content Hub
- A custom connector

Not everyone who uses these connectors needs to revoke refresh tokens. It depends on how your connector was set up.

Some connectors ask each user to sign in to your external system, such as your DAM, from GraFx Studio. In the connector settings, this is called **OAuth 2.0 Authorization Code**.

After a user signs in, the external system gives GraFx a **refresh token**. It works like a long-lasting pass: GraFx can use it to connect again without asking the user to sign in. Changing a password or client secret doesn't always cancel these passes, so you need to revoke them too.

1. Check whether your connector uses OAuth 2.0 Authorization Code. Ask the person who set it up, or ask your users whether they sign in to the external system from GraFx Studio. If you are still not sure, check **Browser authentication** on the connector's **Authentication** tab when your environment is available.
2. If it does, ask the administrator of the external system to revoke all refresh tokens and active sessions that were given to the GraFx application. The name of this option is different in each system.
3. Tell your users that they need to sign in to the external system again when they next use the connector.

### Find your connector credentials

List the external systems your connectors use, such as a DAM or PIM. For each one, ask the owner:

- Who can create new credentials?
- Do the old credentials stop working as soon as new ones are created?
- Which of your GraFx environments use them?
- What are the correct base URL, allowed domains, and token and authorization endpoints? The endpoints are the addresses that the connector uses to sign in.

### Check the allowed domains of your connectors

!!! warning "The rules for allowed domains have changed"

    A connector that worked before can stop until you update its allowed domains.

Each connector has a list of **allowed domains**: the addresses that it can use. These rules now apply to connectors with a login, to uploads, and to every data connector that supplies the data of an output:

| Entry | What it allows |
|---|---|
| `dam.example.com` | Only this address |
| `example.com` | Only this address. It does **not** include `dam.example.com` |
| `*.example.com` | All subdomains, such as `dam.example.com`. It does **not** include `example.com` |
| An empty entry, or a form such as `*example.com` or `api.*.com` | Nothing |

**Redirects:** some systems send a request on to another address, for example to the storage or CDN (content delivery network) that holds the images. GraFx follows such a redirect only when the new address is also in the allowed domains.

1. Ask the owner of each external system: "Which addresses does the connector call, and does your system redirect to other addresses, such as a storage or CDN address?"
2. Write down every address. Use the exact address, or `*.example.com` if there are several subdomains.
3. When your environment is available, update the allowed domains:
    - **For a connector that you can edit in the environment settings:** open the connector, go to the **Configuration** tab, and update **Allowed domain** under **Proxy settings**. Add one entry for each address, and click **Save**.
    - **For a custom connector that you published with the Connector CLI:** publish it again with the same `--connectorId` and the complete list in `--proxyOption.allowedDomains`.
4. If the connector has credentials, [replace them](#replace-your-connector-credentials) first. Open a template that uses the connector and check that the images or data load. Then generate output from it. Do both, because a connector, such as a data connector without a login, can work in the editor and still fail in output.

GraFx follows up to 5 redirects, and only for requests that read data. It does not follow a redirect from `https` to `http`. If your system does this, enter the final `https` address in the connector. If there is no `https` address, ask the owner of the external system to provide one.

A connector can only use the GraFx environment that it belongs to. If you use a connector to get files from another one of your environments, contact [support@chili-publish.com](mailto:support@chili-publish.com).

### Update your firewall or allowlist

Skip this section if you don't restrict access to your systems by IP address.

**Our public IP addresses have changed.** A firewall or allowlist (a list of addresses that can connect to your system) that only accepts our previous addresses will block GraFx Studio until you add the new ones.

This affects you if your connectors use a system that you protect by IP address, such as a DAM, PIM, or your own service.

1. Ask your network or IT team whether any firewall or allowlist contains our previous IP addresses.
2. Contact [support@chili-publish.com](mailto:support@chili-publish.com) to get the new IP addresses. Include your environment name.
3. Add the new IP addresses to your firewall or allowlist.
4. Remove our previous IP addresses, so that they no longer have access to your systems.

## When your environment is available

Wait until your environment is available, then work through these steps in order.

If your environment uses a GraFx Studio version below 1.46, [update it](../studio-integrations/index.md#update-your-environment-to-grafx-studio-146-or-later) first.

### Replace your connector credentials

!!! warning "You must replace the credentials of every connector"

    This includes client secrets, passwords, private keys, and API keys.

    **Create new credentials in the external system, enter them in GraFx, and revoke the old ones.** If you change them only in GraFx, the old credentials still give access to your external system.

!!! warning "Update every environment"

    Each environment has its own connector settings. When you change credentials in an external system, **go through each of your environments, including sandbox environments, and update the credentials of every connector that uses them**. Until you do, those connectors won't work.

To find your connectors, open the settings of your environment and select the **Connectors** tab. See [Connector Hub](/GraFx-Studio/guides/connector-hub/). For each connector, follow these steps. If a connector has no credentials, such as a CSV connector that uses a public URL, you only need to do steps 1 and 6.

1. On the **Configuration** tab, compare the runtime options, such as the base URL, with the correct values from the owner of the external system. Then update the allowed domains with the list you prepared, including any redirect addresses, and click **Save**. If you published the connector with the Connector CLI, you can't edit it there: publish it again instead. The rules have changed: see [Check the allowed domains of your connectors](#check-the-allowed-domains-of-your-connectors). We scanned the connector settings, but also review them yourself.
2. If you haven't done so yet, create new credentials in the external system. In some systems, the old credentials stop working immediately.
3. On the **Authentication** tab, enter the new credentials for **both server and browser authentication**. GraFx uses server authentication to generate output, and browser authentication in the editor. If both share one setup, you only need to enter the credentials once. If you published the connector with the Connector CLI, you can't edit it there: use the `set-auth` command instead. See **Custom connectors** below these steps.
4. Compare the token and authorization endpoints with the correct values from the owner.
5. If the connector has a **Test authentication** button, use it to check the new credentials. Then save.
6. Open a template that uses the connector, and generate output from it. This tests both types of authentication.
7. In every other environment that uses the same credentials, repeat steps 1 and 3 to 6 with the new credentials.
8. If you haven't done so yet, revoke the old credentials in the external system once every environment uses the new ones. If browser authentication is set to **OAuth 2.0 Authorization Code**, also [revoke the refresh tokens](#revoke-refresh-tokens-if-your-users-sign-in-themselves).

**If you find something you don't recognize,** take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it.

??? note "Setup guides and videos"

    The setup guides show where to find each setting:

    - [Acquia DAM](/GraFx-Studio/connectors/connector-acquia-dam/)
    - [Bynder](/GraFx-Studio/connectors/connector-bynder/) ([video: how to add the connector](https://www.youtube.com/watch?v=Cj4gMex9cJ4))
    - [Canto](/GraFx-Studio/connectors/connector-canto/)
    - [CSV](/GraFx-Studio/connectors/connector-csv-data/)
    - [Google Sheets](/GraFx-Studio/connectors/connector-google-sheets-data/) ([video: how to add the connector](https://www.youtube.com/watch?v=a36e3UKUBt8))
    - [Kadanza DAM](/GraFx-Studio/connectors/connector-kadanza/)
    - [Keepeek](/GraFx-Studio/connectors/connector-keepeek-media/)
    - [Lytho](/GraFx-Studio/connectors/connector-lytho/)
    - [Sitecore Content Hub](/GraFx-Studio/connectors/connector-sitecore-content-hub/)

??? note "Which credentials to replace"

    What you need to replace depends on how the connector signs in:

    - **Client ID and client secret:** most DAM connectors.
    - **User name and password:** connectors that sign in with a fixed account.
    - **Service account key:** the Google Sheets connector.
    - **Header value, such as an API key:** custom connectors that use a static key.

??? note "Kadanza DAM"

    You can only reconnect the Kadanza DAM connector once your Kadanza DAM instance is also available.

??? note "Custom connectors"

    If you published the connector with the Connector CLI, replace the credentials with the `set-auth` command. Run it once for `browser` and once for `server`. See [Authorization for connectors](/GraFx-Developers/connectors/authorization-for-connectors/).

    The authorization data file contains your credentials in plain text. Don't commit it to a repository, and delete it when you are done.

    If your custom connector uses the authentication type **Chili**, see [Authentication type Chili](/GraFx-Developers/connectors/authorization-for-connectors/#authentication-type-chili) for what it can call.

## Check that everything works

Test before you restart automated jobs or invite users back.

### Connectors in the editor

- Each connector shows assets or data from its external system. If it doesn't, check that your [firewall or allowlist](#update-your-firewall-or-allowlist) accepts our new IP addresses.
- If you see the error "The requested domain is not allowed for this connector" or "The external server redirected to a domain that is not allowed for this connector", [check the allowed domains](#check-the-allowed-domains-of-your-connectors).
- Connectors work in every environment that uses them.

### Connectors in output

- Output that uses a connector contains the correct assets and data. Test this for each connector, because the editor and output can use different credentials.

Then restart your automated jobs in small batches, starting with the most important ones.

## Need help?

If you have questions, or are not sure whether a step applies to you, contact us through the [Support Portal](https://mysupport.chili-publish.com/). You can also email [support@chili-publish.com](mailto:support@chili-publish.com).

Include your environment name, the step you are on, and any error message. Never send passwords, client secrets, or API keys by email.

<script src="../filter.js"></script>
