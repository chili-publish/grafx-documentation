---
title: "Service restoration guide: GraFx Platform"
hide:
  - navigation
  - toc
---

# Service restoration guide: GraFx Platform

!!! success "Status: Services restored, some functionality limited"

    **Last updated: 27 December 2026**

    All systems have been restored and are back online. Some functionality is still limited. See the [known limitations](#known-limitations). For the current status, see the [service disruption page](/landing/service-disruption-2026/).

These pages describe how to prepare and reconnect. They also answer frequently asked questions and list the [known limitations](#known-limitations). We will provide environment-specific instructions where needed.

**Start with [Prepare now](#prepare-now).** [Change your credentials](#change-your-credentials-and-secrets) first. Then continue with [When your environment is available](#when-your-environment-is-available).

If you receive environment-specific instructions that differ from these pages, follow those instructions.

<div id="page-filter"></div>

## Find what applies to you

More than one row can apply to you. If you coordinate the work, send each page to the person who is responsible for that part.

| Your situation | What you need to do |
|---|---|
| **Your own portal, website, or system connects to GraFx Studio** | Create new client secrets. The old ones will not work. See [GraFx Studio integrations](studio-integrations/index.md). |
| **GraFx Studio gets images or data from another system**, such as a DAM (digital asset management) or PIM (product information management) system | Create new credentials in that system now, then enter them in GraFx when your environment is available. The old credentials still give access to your system until you revoke them there. See [GraFx Studio connectors](studio-connectors/index.md). |
| **You use GraFx Studio**, with or without integrations | Check that your environment uses version 1.46 or later. See [how to update your environment](studio-integrations/index.md#update-your-environment-to-grafx-studio-146-or-later). |
| **You use GraFx Publisher** | Reset your BackOffice passwords, because the old ones will not work. Then review your external systems, External Assets, External Snippets, and the URLs in your Image Conversion Profiles. The SOAP API is not available. See [GraFx Publisher](publisher/index.md). |
| **Your users sign in with single sign-on** through OpenID Connect (OIDC) | [Replace your OIDC client secret](#replace-your-oidc-client-secret) now. Other GraFx Platform users don't need to reset their password. |
| **Your firewall or allowlist only accepts our IP addresses** | Our IP addresses have changed. Contact [support@chili-publish.com](mailto:support@chili-publish.com) to get the new ones for [GraFx Studio](studio-connectors/index.md#update-your-firewall-or-allowlist) or [GraFx Publisher](publisher/index.md#update-your-firewall-or-allowlist). |
| **You use our plugins for Adobe® InDesign®, Adobe® Illustrator®, or Adobe® Photoshop®** | You don't need to do anything. The plugins will continue to work. |
| **You use GraFx Media or GraFx Experience** | You don't need to review anything in these products. |
| **You use Kadanza DAM** | You don't need to do anything in Kadanza DAM itself. If you use the Kadanza DAM connector in GraFx Studio, [replace its credentials](studio-connectors/index.md#replace-your-connector-credentials). |

## Known limitations

- **GraFx Publisher:** [The SOAP API is not available](publisher/index.md#move-from-soap-to-rest). Use the REST API.
- **GraFx Publisher:** [API keys for the Anonymous user](publisher/index.md#create-an-api-key-with-a-backoffice-user) do not work at this time. Create an API key with a BackOffice user instead.
- **GraFx Publisher:** [You can't build download URLs yourself](publisher/index.md#check-how-your-integrations-get-download-urls). Get them from the task response.
- **GraFx Publisher:** [3D and folding features](publisher/index.md#3d-and-folding-features) are not functioning properly.
- **GraFx Publisher:** [Custom commands in Image Transformations](publisher/index.md#check-your-image-transformations-for-custom-commands) are no longer available, and there is no replacement. Existing ones are ignored.
- **GraFx Studio:** [Versions below 1.46 are not supported](studio-integrations/index.md#prepare-your-integration-for-grafx-studio-146-or-later).

## Your data

All data has been restored. We have run scans and verified it.

You still need to replace your credentials, as described on the page for each product. Also review your URLs and settings. Each page shows you which ones.

If you use GraFx Publisher documents with JavaScript actions, also [review those actions](publisher/index.md#review-javascript-actions-in-your-documents).

## Prepare now

Complete these steps first.

### Change your credentials and secrets

**Do this first.** Change every credential and secret that you have stored in GraFx or shared with us.

- **Outside CHILI GraFx:** change the credentials of your external systems and your identity provider now. You don't need to wait for your environment.
- **Inside CHILI GraFx:** you can only change these when your environment is available. See [Credentials you can only change later](#credentials-you-can-only-change-later).

#### Credentials of your external systems

These are the credentials that GraFx uses to connect to your systems, such as your DAM, PIM, data sources, Enfocus Switch, or Xinet. They include passwords, client secrets, API keys, and any code or token that is part of a URL.

1. Create new credentials in each external system.
2. Store them securely. You will enter them in GraFx when your environment is available.
3. Revoke the old credentials. If another system also uses them, update that system first.
4. If your users sign in to an external system from GraFx Studio with their own account, also [revoke the refresh tokens](studio-connectors/index.md#revoke-refresh-tokens-if-your-users-sign-in-themselves).

#### Replace your OIDC client secret

This only applies if your users sign in with single sign-on through OpenID Connect (OIDC).

1. Create a new client secret for the CHILI GraFx application in your identity provider.
2. Contact [support@chili-publish.com](mailto:support@chili-publish.com) to share the new secret with us. Don't include the secret in your first message. We will agree on a secure way to share it.
3. Revoke the old secret.

#### Credentials you use in more than one place

If you use the same password or key for GraFx and for another system, change it in the other system now. Use a unique password for each system.

#### Credentials you can only change later

You create these in GraFx, so you can only change them when your environment is available:

- [Client secrets of your GraFx Studio integrations](studio-integrations/index.md#replace-integration-credentials)
- [Passwords of your GraFx Publisher BackOffice users](publisher/index.md#reset-or-delete-backoffice-users)

### List everything that connects to GraFx

For each connected system, write down its owner, where the credential is stored, and what stops working without it. Don't put the credentials themselves in this list.

The [Studio integrations](studio-integrations/index.md), [Studio connectors](studio-connectors/index.md), and [Publisher](publisher/index.md) pages describe what to look for.

### Pause automated jobs

Pause scheduled jobs, queues, and automatic retries that call GraFx. This prevents failed logins, and too many requests at once when your environment is available. Keep a list of the work you need to run again.

### Plan the work

- **Choose who does what.** You need an Environment Admin for environment settings, and someone who can update and deploy your own systems.
- **Check that you can deploy.** If your organization doesn't allow changes during the holidays, ask for an exception now.
- **Involve your security and privacy teams** in reviewing these actions.
- **Decide what comes first.** Put your most important workflows at the top of the list.
- **Tell your users.** Let them know that some functionality is still limited, and to watch for suspicious login attempts and phishing messages, including messages that claim to come from CHILI publish. GraFx Platform users don't need to reset their password.

## When your environment is available

Complete the [Prepare now](#prepare-now) steps first. Then work through these steps.

### Test your single sign-on

If you use single sign-on with OIDC, test that your users can sign in. If they can't, contact [support@chili-publish.com](mailto:support@chili-publish.com) to check that your [new client secret](#replace-your-oidc-client-secret) is in place.

### Review users and access

1. Review the users in your environment, and check that their [roles](/CHILI-GraFx/users/roles/) are correct.
2. [Deactivate](/CHILI-GraFx/users/deactivate/) any user who no longer needs access.

**If you find something you don't recognize,** take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it.

### Continue with your products

- [GraFx Studio integrations](studio-integrations/index.md#when-your-environment-is-available)
- [GraFx Studio connectors](studio-connectors/index.md#when-your-environment-is-available)
- [GraFx Publisher](publisher/index.md#when-your-environment-is-available)

## Need help?

If you have questions, or are not sure whether a step applies to you, contact us through the [Support Portal](https://mysupport.chili-publish.com/). You can also email [support@chili-publish.com](mailto:support@chili-publish.com).

Include your environment name, the step you are on, and any error message. Never send passwords, client secrets, or API keys by email.

<small>Adobe, InDesign, Illustrator, and Photoshop are either registered trademarks or trademarks of Adobe in the United States and/or other countries.</small>

<script src="filter.js"></script>
