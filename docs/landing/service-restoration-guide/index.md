---
title: "Service restoration guide: GraFx Platform"
hide:
  - navigation
  - toc
---

# Service restoration guide: GraFx Platform

!!! info "Services are still offline"

    **Last updated: 27 December 2026**

    For the current status, see the [service disruption page](/landing/service-disruption-2026/). We will contact you directly as soon as your environment is available.

We know this disruption has a significant impact on your work. These pages help you prepare, so that you can reconnect as quickly as possible once your environment is available.

**Start with [Prepare now](#prepare-now) as soon as possible**, especially [changing your credentials](#change-all-your-known-credentials-and-secrets). You can do the remaining steps when your environment is available.

If the instructions we send you for your environment differ from these pages, follow the instructions we send you.

<div id="page-filter"></div>

## Find what applies to you

More than one row can apply to you. If you coordinate the work, send each page to the person who is responsible for that part.

| Your situation | What you need to do |
|---|---|
| **Your own portal, website, or system connects to GraFx Studio** | Create new client secrets. The old ones will not work. See [GraFx Studio integrations](studio-integrations/index.md). |
| **GraFx Studio gets images or data from another system**, such as a DAM (digital asset management) or PIM (product information management) system | Create new credentials in that system now, then enter them in GraFx when your environment is available. The old credentials still give access to your system until you revoke them there. See [GraFx Studio connectors](studio-connectors/index.md). |
| **You use GraFx Studio**, with or without integrations | Check that your environment uses version 1.46 or later. See [how to update your environment](studio-integrations/index.md#update-your-environment-to-grafx-studio-146-or-later). |
| **You use GraFx Publisher** | Reset your BackOffice passwords, because the old ones will not work. Then review your external systems, External Assets, and External Snippets. The SOAP API is not available. See [GraFx Publisher](publisher/index.md). |
| **Your users sign in with single sign-on** through OpenID Connect (OIDC) | [Replace your OIDC client secret](#replace-your-oidc-client-secret) now. Other GraFx Platform users don't need to reset their password. |
| **Your firewall or allowlist only accepts our IP addresses** | Our IP addresses have changed. Contact [support@chili-publish.com](mailto:support@chili-publish.com) to get the new ones for [GraFx Studio](studio-connectors/index.md#update-your-firewall-or-allowlist) or [GraFx Publisher](publisher/index.md#update-your-firewall-or-allowlist). |
| **You use our plugins for Adobe® InDesign®, Adobe® Illustrator®, or Adobe® Photoshop®** | You don't need to do anything. The plugins will continue to work. |
| **You use GraFx Media or GraFx Experience** | You don't need to review anything in these products. |
| **You use Kadanza DAM** | You don't need to do anything in Kadanza DAM itself. If you use the Kadanza DAM connector in GraFx Studio, [replace its credentials](studio-connectors/index.md#replace-your-connector-credentials). |

## Your data

All data has been restored. We have run scans and verified it.

You still need to replace your credentials, as described on the page for each product. We also strongly recommend that you review your URLs and settings. Each page shows you which ones.

If you use GraFx Publisher documents with JavaScript actions, also [review those actions](publisher/index.md#review-javascript-actions-in-your-documents).

## Prepare now

You can complete these steps while services are offline.

### Change all your known credentials and secrets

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

Pause scheduled jobs, queues, and automatic retries that call GraFx. This prevents failed logins, and too many requests at once when services return. Keep a list of the work you need to run again.

### Plan the work

- **Choose who does what.** You need an Environment Admin for environment settings, and someone who can update and deploy your own systems.
- **Check that you can deploy.** If your organization doesn't allow changes during the holidays, ask for an exception now.
- **Decide what comes first.** Put your most important workflows at the top of the list.
- **Tell your users.** Let them know that some capabilities may be limited at first. GraFx Platform users don't need to reset their password.

## When your environment is available

Wait until we confirm that your environment is available.

### Test your single sign-on

If you use single sign-on with OIDC, test that your users can sign in. If they can't, contact [support@chili-publish.com](mailto:support@chili-publish.com) to check that your [new client secret](#replace-your-oidc-client-secret) is in place.

### Review users and access

1. Review the users in your environment, and check that their [roles](/CHILI-GraFx/users/roles/) are correct.
2. [Deactivate](/CHILI-GraFx/users/deactivate/) any user who no longer needs access.

**Found something you don't recognize?** Take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it.

### Continue with your products

- [GraFx Studio integrations](studio-integrations/index.md#when-your-environment-is-available)
- [GraFx Studio connectors](studio-connectors/index.md#when-your-environment-is-available)
- [GraFx Publisher](publisher/index.md#when-your-environment-is-available)

## Need help?

If you have any follow-up questions, need assistance, or are not sure whether a step applies to you, please contact support at [support@chili-publish.com](mailto:support@chili-publish.com).

Include your environment name, the step you are on, and any error message. Never send passwords, client secrets, or API keys by email.

<small>Adobe, InDesign, Illustrator, and Photoshop are either registered trademarks or trademarks of Adobe in the United States and/or other countries.</small>

<script src="filter.js"></script>
