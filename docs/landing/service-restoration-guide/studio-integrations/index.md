---
title: "Service restoration guide: GraFx Studio integrations"
hide:
  - navigation
  - toc
---

# Service restoration guide: GraFx Studio integrations

[Start page](../index.md) · **GraFx Studio integrations** · [GraFx Studio connectors](../studio-connectors/index.md) · [GraFx Publisher](../publisher/index.md)

First, complete the **Prepare now** steps on the [start page](../index.md#prepare-now). Then do the **Prepare now** steps on this page. Do both as soon as possible. You can do the other steps when your environment is available.

For the current status, see the [service disruption page](/landing/service-disruption-2026/).

This page covers the systems that connect to GraFx Studio, such as your portals, back-end services, and embedded editors. It also covers the GraFx Studio version of your environment. For connections from GraFx Studio to a DAM (digital asset management) system, a PIM (product information management) system, or a data source, see [GraFx Studio connectors](../studio-connectors/index.md).

**On this page**

- [Prepare now](#prepare-now)
    - [Find your integrations](#find-your-integrations)
    - [Find your embedded editors](#find-your-embedded-editors)
    - [Prepare your integration for GraFx Studio 1.46 or later](#prepare-your-integration-for-grafx-studio-146-or-later)
    - If your integration sends `engineVersion`: [Check the engine version in your output requests](#check-the-engine-version-in-your-output-requests)
- [When your environment is available](#when-your-environment-is-available)
    - Everyone who uses GraFx Studio: [Update your environment to GraFx Studio 1.46 or later](#update-your-environment-to-grafx-studio-146-or-later)
    - If your own systems connect to GraFx Studio: [Replace integration credentials](#replace-integration-credentials)
    - If you embed the editor: [Update your embedded editors](#update-your-embedded-editors)
- [Check that everything works](#check-that-everything-works)

<div id="page-filter"></div>

## Prepare now

### Find your integrations

Look for the **Client ID** and **Client Secret** of each GraFx integration in your back-end services, web portals, automation tools, and secret stores. For each integration, write down every system that uses it and who can update that system.

### Find your embedded editors

List the portals and applications that embed the GraFx Studio editor, and who can deploy changes to them.

### Prepare your integration for GraFx Studio 1.46 or later

!!! warning "Versions below 1.46 are no longer supported"

    If your environment or integration uses an earlier version, you must update both. They must use the same major and minor version.

    **This is an exception to our support policy.** We normally support each minor version for [up to one year after its release](/GraFx-Developers/grafx-studio/integration-overview/05-versioning/#one-year-grace-period). For this restoration, that period does not apply to versions below 1.46, even if they were released less than a year ago.

Find the version that each of your integrations loads. If it is below 1.46, prepare the change now, and deploy it when you [update your environment](#update-your-environment-to-grafx-studio-146-or-later). Replace `1.46` in these examples with the version you choose for your environment.

=== "Node (Studio SDK)"

    1. In your `package.json`, set the version:

        ```json
        {
          "dependencies": {
            "@chili-publish/studio-sdk": "~1.46.0"
          }
        }
        ```

    2. Run `npm install`.
    3. Run `npm ls @chili-publish/studio-sdk` to check the installed version.
    4. Rebuild your application.

=== "CDN (Studio UI)"

    Find the script that loads Studio UI, and change the version in its URL:

    ```html
    <script
      type="module"
      src="https://studio-cdn.chiligrafx.com/studio-ui/1.46/latest/es-module/bundle.js"
    ></script>
    ```

If your environment is set to **Latest**, your integration must load the latest version too. See [Guidance for integrators](/GraFx-Developers/grafx-studio/integration-overview/05-versioning/#guidance-for-integrators).

### Check the engine version in your output requests

Skip this section if your integration doesn't send `engineVersion` when it generates output through the Environment API.

Older engine versions are no longer supported. A request that names one gets the error 400 "Engine version '...' is not supported", and no output is generated.

1. Search your code for `engineVersion`.
2. We recommend that you remove it. GraFx then uses the engine version that belongs to your environment.
3. If you need a fixed version, use the engine version that matches your SDK version (1.46 or later). You can only look it up when your environment is available: see [Reading Available Versions](/GraFx-Developers/grafx-studio/integration-overview/05-versioning/#reading-available-versions). Send only the number. Text such as `latest` is refused.
4. When your environment is available, compare some documents. A newer engine can render a document slightly differently.

## When your environment is available

Wait until your environment is available, then work through these steps in order.

### Update your environment to GraFx Studio 1.46 or later

!!! note "Before you update"

    - Templates and projects that you save in a newer version can't be opened in an older one.
    - From version 1.46, superscript and subscript text can look slightly different. See [how to check your templates](/release-notes/2026/07/15/upcoming-change-superscript-and-subscript-rendering-in-grafx-studio/).

If your environment is set to a specific version, it does not move to a newer version by itself. An Environment Admin must change it.

1. In your environment settings, find **GraFx Studio version**. See [Manage environment version](/CHILI-GraFx/guides/manage-environment-version/).
2. If it is set to 1.45 or older, choose 1.46 or newer. If it is set to **Latest**, you don't need to change it.
3. Deploy the [change to your integration](#prepare-your-integration-for-grafx-studio-146-or-later), so that both use the same major and minor version.
4. Clear any cached copies of your pages.

Your own portal or embedded editor will not work until you also [replace the integration credentials](#replace-integration-credentials). Test it after that.

### Replace integration credentials

!!! warning "Create a new client secret: the old ones will not work"

    You must create a new client secret for each integration, then enter it in **every system that uses the integration**. Until you do, those systems can't connect to GraFx.

    Have someone who can update those systems ready before you start.

!!! warning "Don't create a new integration"

    If you create a new integration, you will **lose access to all projects** that belong to the old one. Create a new client secret for your existing integration instead. This keeps your projects.

In GraFx, the button that creates a new client secret is called **Rotate client secret**. This video shows how to use it:

<iframe width="560" height="315" src="https://www.youtube.com/embed/n9tHQyE0vWU" title="How to rotate your client secret on the CHILI GraFx Platform" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

For each integration in your environment:

1. Go to [Environments](https://chiligrafx.com/environments), click the pencil icon to the right of the environment, and open the **Integrations** tab. Then select the integration.
2. On the **Permissions** tab, check that the integration only has the permissions it needs.
3. On the **General** tab, select **Rotate client secret**.
4. Store the new client secret securely, and **update every system that uses it**.
5. Clear any access tokens your systems have cached, then request a new one. We have invalidated all existing access tokens.
6. Test that each system can connect.

Repeat these steps for each of your environments, including sandbox environments.

For screenshots, see [Managing integrations](/GraFx-Developers/environment-api/02-managing-integrations/).

**If you find something you don't recognize,** take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it. Do this before you change the integration.

### Update your embedded editors

1. Check that the client secret isn't in any front-end code. If it is, move it to your back end, then create another new client secret.
2. Enter the newest client secret in the back-end service that requests access tokens for the editor.
3. Check that the token you pass to the editor only has the permissions the editor needs.
4. Deploy your changes, then open, edit, and save a test project.

## Check that everything works

Test before you restart automated jobs or invite users back.

### Templates and output

- Templates open correctly.
- Your systems can request an access token and call the API.
- You can generate output in each format you use.
- If an output that you started before the service disruption still shows that it is in progress, start it again.

### Portals and embedded editors

- Your own portal or embedded editor loads, and you can open, edit, and save a test project.

Then restart your automated jobs in small batches, starting with the most important ones.

## Need help?

If you have questions, or are not sure whether a step applies to you, contact us through the [Support Portal](https://mysupport.chili-publish.com/). You can also email [support@chili-publish.com](mailto:support@chili-publish.com).

Include your environment name, the step you are on, and any error message. Never send passwords, client secrets, or API keys by email.

<script src="../filter.js"></script>
