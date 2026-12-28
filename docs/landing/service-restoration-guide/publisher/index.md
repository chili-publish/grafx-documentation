---
title: "Service restoration guide: GraFx Publisher"
hide:
  - navigation
  - toc
---

# Service restoration guide: GraFx Publisher

[Start page](../index.md) · [GraFx Studio integrations](../studio-integrations/index.md) · [GraFx Studio connectors](../studio-connectors/index.md) · **GraFx Publisher**

First, complete the **Prepare now** steps on the [start page](../index.md#prepare-now). Then do the **Prepare now** steps on this page. Do both as soon as possible. You can do the other steps when your environment is available.

For the current status, see the [service disruption page](/landing/service-disruption-2026/).

**On this page**

- [Prepare now](#prepare-now)
    - Everyone: [Change the credentials of your external systems](#change-the-credentials-of-your-external-systems)
    - If you use the SOAP API: [Move from SOAP to REST](#move-from-soap-to-rest)
    - If you use Enfocus Switch: [Check your GraFx Publisher app for Enfocus Switch](#check-your-grafx-publisher-app-for-enfocus-switch)
    - If your integrations download output: [Check how your integrations get download URLs](#check-how-your-integrations-get-download-urls)
    - Everyone: [Find the users your integrations use](#find-the-users-your-integrations-use)
    - Everyone: [Find the correct URLs of your external systems](#find-the-correct-urls-of-your-external-systems)
    - If you embed the editor: [Find your embedded editors](#find-your-embedded-editors)
    - If you use 3D or folding: [3D and folding features](#3d-and-folding-features)
    - If you restrict access by IP address: [Update your firewall or allowlist](#update-your-firewall-or-allowlist)
- [When your environment is available](#when-your-environment-is-available)
    - Everyone: [Reset or delete BackOffice users](#reset-or-delete-backoffice-users)
    - If your integrations use API keys for the Anonymous user: [Create an API key with a BackOffice user](#create-an-api-key-with-a-backoffice-user)
    - Everyone: [Check the rights of your integration users](#check-the-rights-of-your-integration-users)
    - Everyone: [Review your external systems](#review-your-external-systems), including old settings you no longer use
    - If you use External Assets or External Snippets: [Review their URLs](#review-external-assets-and-external-snippets)
    - If you use Image Conversion Profiles: [Review their URLs](#review-your-image-conversion-profiles)
    - If you use Image Transformations: [Check for custom commands](#check-your-image-transformations-for-custom-commands)
    - If your integrations send data in the URL: [Review your query strings](#review-your-query-strings)
    - If your documents use JavaScript actions: [Review those actions](#review-javascript-actions-in-your-documents)
- [Check that everything works](#check-that-everything-works)

<div id="page-filter"></div>

## Prepare now

### Change the credentials of your external systems

**Do this first.** You don't need to wait for your environment.

This applies to any system that GraFx Publisher connects to with a password, key, code, or token, including one that is **part of a URL**. Think of your DataSources, Dynamic Assets Providers, Xinet, Switch, External Assets, External Snippets, and the URLs in your Image Conversion Profiles.

1. Ask the owner of each external system to create new credentials.
2. Store them securely. You will [enter them in GraFx Publisher](#review-your-external-systems) when your environment is available.
3. Revoke the old credentials. If another system also uses them, update that system first.

You can only [reset the passwords of your BackOffice users](#reset-or-delete-backoffice-users) when your environment is available.

### Move from SOAP to REST

!!! warning "The SOAP API is not available"

    Integrations that use the SOAP API will not work when your environment is available. SOAP has been deprecated since 2022. To reconnect these integrations, move them to our REST API.

**Not sure whether you use SOAP?** Ask your integration teams to search their code and settings for `main.asmx`. All SOAP requests go to that address. If they don't find it, you can skip this section.

**If you use SOAP:** see [SOAP to REST](https://chilipublishdocs.atlassian.net/wiki/spaces/CPDOC/pages/1649934354/SOAP+to+REST). Start planning now, because your developers need to rewrite the functions that make the requests.

### Check your GraFx Publisher app for Enfocus Switch

Skip this section if you don't use Enfocus Switch.

Make sure that your Switch flows use the latest version of the [GraFx Publisher app in the Enfocus Appstore](https://www0.enfocus.com/en/appstore/product/grafx-publisher). It uses the REST API, so it still works without SOAP.

When your environment is available, you also need to [update the credentials in the app](#review-the-grafx-publisher-app-in-enfocus-switch).

### Check how your integrations get download URLs

Skip this section if your integrations don't download output, such as PDFs, from GraFx Publisher.

!!! warning "You can no longer build the download URL yourself"

    Always get the download URL from the response of the completed task. Integrations that build a `download_tempFile.aspx` URL themselves will not work when your environment is available.

**What changed:** the `relativeURL` in the task response now contains an expiry time (`expires`) and a signature (`signature`). GraFx Publisher creates these values for each file, so your integration can't create them.

The task response contains a `result` attribute, which is XML inside XML. These shortened examples show that XML after you parse it. All values are examples.

=== "New response"

    ```xml
    <result openInBrowser="true"
      url="https://example.blob.core.windows.net/cpo-downloads/EXAMPLE-FILE-ID?sv=2025-11-05&amp;se=2027-01-15T12%3A00%3A00Z&amp;sr=b&amp;sp=r&amp;sig=EXAMPLE-SIGNATURE"
      relativeURL="your-environment/download_tempFile.aspx?path=%5cEXAMPLE_pdfgen%5cMyDocument.pdf&amp;expires=1800014400&amp;signature=EXAMPLE-SIGNATURE" />
    ```

=== "Old response"

    ```xml
    <result openInBrowser="true"
      url="https://example.blob.core.windows.net/cpo-downloads/EXAMPLE-FILE-ID?sv=2024-05-04&amp;se=2024-10-29T12%3A00%3A00Z&amp;sr=b&amp;sp=r&amp;sig=EXAMPLE-SIGNATURE"
      relativeURL="Admin/download_tempFile.aspx?path=%5cEXAMPLE_pdfgen%5cMyDocument.pdf" />
    ```

Ask your integration teams to do the following:

1. Search your code for `download_tempFile.aspx`. If your code builds this URL, for example from a file path, you must change it.
2. Wait until the task is finished, and check that `succeeded` is `True`.
3. Parse the `result` attribute as XML, then read the `url` attribute. This is the complete download URL.
4. Use the URL exactly as you receive it. Don't change or remove any part of it. If you read the value without an XML parser, replace each `&amp;` with `&`.
5. Download the file before the URL expires. Don't store the URL to use it later.

### Find the users your integrations use

Ask your integration teams which GraFx Publisher BackOffice users your integrations sign in with. Check your web-to-print or e-commerce systems, and any custom scripts.

For each user, write down the user name, the systems that use it, and who can update the password there.

### Find the correct URLs of your external systems

If you use DataSources, Dynamic Assets Providers, Xinet Servers, Switch Servers, External Assets, External Snippets, or Image Conversion Profiles with a **Processing URL** or **Error URL** in GraFx Publisher, ask the owners of those external systems for the correct URLs. You need them to check your settings later. Also find out who can create new credentials in each system.

### Find your embedded editors

List the portals and applications that embed the GraFx Publisher editor, and who can deploy changes to them.

### 3D and folding features

3D and folding features in GraFx Publisher are not functioning properly. If you don't use them, this doesn't affect you.

### Update your firewall or allowlist

Skip this section if you don't restrict access to your systems by IP address.

**Our public IP addresses have changed.** A firewall or allowlist (a list of addresses that can connect to your system) that only accepts our previous addresses will block GraFx Publisher until you add the new ones.

This affects you if GraFx Publisher connects to a system that you protect by IP address. For example, your External Assets, External Snippets, DataSources, or Dynamic Assets Providers may run on a server that only accepts our addresses.

1. Ask your network or IT team whether any firewall or allowlist contains our previous IP addresses.
2. Contact [support@chili-publish.com](mailto:support@chili-publish.com) to get the new IP addresses. Include your environment name.
3. Add the new IP addresses to your firewall or allowlist.
4. Remove our previous IP addresses, so that they no longer have access to your systems.

## When your environment is available

Wait until your environment is available, then work through these steps in order. Do them in **each of your environments**, including sandbox environments.

### Reset or delete BackOffice users

The users in the GraFx Publisher BackOffice are typically used for integrations or testing. You may have created several over the years. **The old passwords will not work, so you must reset the password of each user that your integrations use.** Deleting the users you don't need is optional.

**Before you start:** check with your integration teams which users they need. An integration stops working if you delete its user.

#### Find your users

1. Sign in to [CHILI GraFx](https://chiligrafx.com/) and open GraFx Publisher for your environment.
2. Go to **Settings**, then select **Users** in the **Users** column.

![The Settings menu in the GraFx Publisher BackOffice, with columns for Document Settings, Export Settings, Users, and External Systems](backoffice-settings-users.png){.screenshot-full}

!!! note "The Anonymous user"

    Leave the **Anonymous** user in place. It has no password to reset. We have removed all API keys for this user, so any integration that used one of those keys will no longer work. API keys for this user do not work at this time. [Create an API key with a BackOffice user](#create-an-api-key-with-a-backoffice-user) instead.

#### Reset the password of a user you need

!!! warning "Update the same password in your integration"

    Changing the password in the BackOffice does not change it in your integration. After you reset a user's password, you must enter the same new password in every integration that uses that user. **Until you do, the integration can't connect to GraFx Publisher.**

    Have someone who can update the integration ready before you reset the password.

    **Using the GraFx Publisher app in Enfocus Switch?** Update the credentials there too. See [Review the GraFx Publisher app in Enfocus Switch](#review-the-grafx-publisher-app-in-enfocus-switch).

1. Select the user in the list.
2. Enter a new, unique password in **Password** and **Confirm Password**.
3. Click **Save Changes**.
4. **Enter the same new password in every integration that uses this user.**
5. Test that each integration can connect.

![The Users page with a user selected, showing the password fields on the right and the Save Changes and Delete buttons below the list](backoffice-users.png){.screenshot-full}

#### Optional: delete users you don't need

You don't have to do this to get your integrations working again. It is good to clean up unused users, either now or at a later date.

1. Confirm with your integration teams that nothing uses this user.
2. Select the user in the list.
3. Click **Delete**.

### Create an API key with a BackOffice user

Skip this section if your integrations don't use API keys for the **Anonymous** user.

!!! warning "Anonymous API keys do not work at this time"

    If an integration uses an API key for the **Anonymous** user, change it to use an API key that you create with a BackOffice user.

1. Choose a BackOffice user for the integration, and [reset its password](#reset-the-password-of-a-user-you-need) if you haven't done so yet.
2. Request an API key with the user name and password of that user. Replace the values between `<` and `>` with your own:

    ```http
    POST https://<your-publisher-host>/rest-api/v1.2/system/apikey?environmentNameOrURL=<your-environment>
    Content-Type: application/json
    Accept: application/json

    {
      "userName": "<user-name>",
      "password": "<password>"
    }
    ```

3. Read two values from the response: `key` is the API key, and `validTill` is the time when it expires, for example `2027-01-15T03:20:45`.
4. Send the `key` value in the `API-KEY` header of your other REST API requests.
5. [Check the rights of the user](#check-the-rights-of-your-integration-users), then test the integration.

**If your integration requests the editor URL with this key,** set `forAnonymousUser` to `false`. The key belongs to a BackOffice user, not to the **Anonymous** user.

```http
GET https://<your-publisher-host>/rest-api/v1.2/resources/documents/<document-id>/urls/editor?forAnonymousUser=false
API-KEY: <key>
```

**API keys expire, typically after 10 hours.** After that, the key no longer works and you need to request a new one.

- **Check how long the key is still valid.** `validTill` is based on the time of the server, not your local time. Compare it with the current server time, which you can get with this request:

    ```http
    GET https://<your-publisher-host>/rest-api/v1.2/system/server/date
    ```

- **Reuse the key.** Store it securely on your server and use it until it is about to expire. We don't recommend that you request a new key for every API request, or each time a user opens the editor.
- **Replace it in time.** Make sure that your integration requests a new key automatically before the old one expires.

Request the key from your server. Never put the user name or password in code that runs in the browser.

**Questions?** Create a support ticket in the [Support Portal](https://mysupport.chili-publish.com/). Don't include your password or API key.

### Check the rights of your integration users

**Enforce rights on API** is a setting of a BackOffice user. When it was off, the API did not check the rights of that user. An integration could work even if its user never had the correct rights.

**Turning this setting off no longer has any effect.** The API now always checks the rights of the user. If a user doesn't have the correct rights, its integration will not work properly.

To give a user the correct rights, add it to a user group:

1. Go to **Settings**, then select **User Groups** in the **Users** column.
2. Select a group, or click **Add New** to create one.
3. Under **Privileges**, select what your integration needs to do. If you are not sure, you can create a group with all privileges selected.
4. Click **Save Changes**.
5. Go to **Settings**, then select **Users** in the **Users** column, and select the user of your integration.
6. Under **Privileges**, select the group in the **Groups** list, then click **Save Changes**.
7. Test the integration.

Repeat these steps for every user that your integrations use.

### Review your external systems

The settings in the **External Systems** column connect GraFx Publisher to other systems. They contain URLs and, in some setups, credentials. Review all four: **DataSources**, **Dynamic Assets Providers**, **Xinet Servers**, and **Switch Servers**.

!!! warning "Change your credentials in both places"

    If a setting contains credentials, you must change them **in the external system and in GraFx Publisher**. This includes any key, code, token, or password that is **part of a URL**.

    **If you change them only in GraFx Publisher, the old credentials still give access to your external system.**

**Check every URL.** The URLs could have been changed during the unauthorized access. Compare each one with the correct URL from the owner of the external system. Don't assume that a URL is correct because it looks familiar.

**If you find something you don't recognize,** take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it. Do this before you correct it.

#### Review your DataSources

1. In the BackOffice, go to **Settings**, then select **DataSources** in the **External Systems** column.
2. Select a DataSource in the list and check its **Type**.
3. Scroll down and review the fields for that type:

    | Type | Check these URLs | Replace these credentials |
    |---|---|---|
    | **External URL** | **Main URL**, **PDF URL**, **Query URL** | Any key, code, token, or password that is **part of a URL** |
    | **Google Spreadsheets** | None | **Client ID**, **Client secret**, **Your access code** |
    | **SalesForce** (no longer supported) | None | **User**, **PW**, **Security Token** |
    | **File Upload** | None | None |

4. Correct any URL that is wrong.
5. If the setting contains credentials, enter the new ones. If you haven't created them yet, do that in the external system first.
6. Click **Save Changes**, then test a document that uses this DataSource.
7. When it works, revoke the old credentials in the external system, if you haven't done so yet.
8. Repeat these steps for every DataSource in the list.

![A DataSource of the External URL type, showing the Main URL, PDF URL, and Query URL fields](datasources-external-url.png){.screenshot-full}

![A DataSource of the Google Spreadsheets type, showing the Client ID, Client secret, and Your access code fields](datasources-google-credentials.png){.screenshot-full}

#### Review your Dynamic Assets Providers

1. Go to **Settings**, then select **Dynamic Assets Providers** in the **External Systems** column.
2. Select a provider in the list and check its **Type**.
3. Review the fields for that type:

    | Type | Check these URLs | Replace these credentials |
    |---|---|---|
    | **URL** | **Low Resolution URL**, **High Resolution URL** | Any key, code, token, or password that is **part of a URL** |
    | **Direct Smile** (no longer supported) | **Base URL** | **User Name** and **Password**, or **Authentication Code** |

4. Correct any URL that is wrong.
5. If the setting contains credentials, enter the new ones. If you haven't created them yet, do that in the external system first.
6. Click **Save Changes**, then test a document that uses this provider.
7. When it works, revoke the old credentials in the external system, if you haven't done so yet.
8. Repeat these steps for every provider in the list.

![A Dynamic Assets Provider of the URL type, showing the Low Resolution URL and High Resolution URL fields](dynamic-assets-providers-url.png){.screenshot-full}

#### Review your Xinet Servers

Xinet has not been supported for some time, but old settings may still contain URLs and credentials.

1. Go to **Settings**, then select **Xinet Servers** in the **External Systems** column.
2. Select a server in the list, and check that its address is correct.
3. If it contains credentials, enter the new ones and click **Save Changes**. If you haven't created them yet, do that in Xinet first.
4. Revoke the old credentials in Xinet, if you haven't done so yet.
5. Repeat these steps for every server in the list.

#### Review your Switch Servers

1. Go to **Settings**, then select **Switch Servers** in the **External Systems** column.
2. Select a server in the list, and check that its address is correct.
3. If it contains credentials, enter the new ones. If you haven't created them yet, do that in Switch first.
4. Click **Save Changes**, then test a workflow that uses this server.
5. When it works, revoke the old credentials in Switch, if you haven't done so yet.
6. Repeat these steps for every server in the list.

#### Review the GraFx Publisher app in Enfocus Switch

If your Switch flows use the GraFx Publisher app, the app has its own copy of your GraFx Publisher credentials.

1. In Enfocus Switch, find every flow that uses the GraFx Publisher app.
2. Check that the app uses the new credentials, not the old ones.
3. Run a test job through each flow.

!!! note "Settings that are no longer supported"

    SalesForce, Direct Smile, and Xinet are no longer supported. Review them anyway. If you find credentials, change or revoke them in the external system, even if you no longer use the connection.

### Review External Assets and External Snippets

Skip this section if you have never used External Assets or External Snippets.

External Assets and External Snippets load content into the GraFx Publisher editor from URLs that you set. Check these URLs in **every saved workspace** and in **the image variables of your documents**.

For each URL:

1. Compare it with the correct URL from the owner of the external system, and correct it if it is wrong.
2. If it contains a code, key, or token used for security, update the URL with the new one. If you haven't created it yet, **do that in the external system first**.
3. When the new URL works, revoke the old code, key, or token in the external system, if you haven't done so yet.

#### Check your saved workspaces

The URLs of the editor panels are saved in the workspace. If you have more than one workspace, each one has its own URLs. **Repeat these steps for every saved workspace**, including workspaces that you rarely use.

1. Open the workspace in the GraFx Publisher editor.
2. Open the **Resources** tab and find the **External Assets** panel.
3. Hover over the panel title and click the pencil icon that appears.
4. Check these URLs:
    - **Directory List URL**
    - **Asset List URL**
    - **Search URL**
    - **Post URL**
5. Correct any URL that is wrong or contains an old security code.
6. Do the same for the **External Snippets** panel. It has the same URLs, except **Post URL**.
7. Save the workspace.

![The properties of the External Assets panel, showing the Directory List, Asset List, Search, and Post URL fields](external-assets-panel.png){.screenshot-full}

![The properties of the External Snippets panel, showing the Directory List, Asset List, and Search URL fields](external-snippets-panel.png){.screenshot-full}

#### Check the image variables in your documents

An image variable can have its own External Assets URLs. Check every document that uses them.

1. Open the document and go to the **Variable Data** tab.
2. Select a variable of the type **Image**.
3. Under **Variable Settings**, open the **Type Specific** tab.
4. If **Source** is set to **External Assets**, click **Popup Properties**.
5. Check the **Directory List URL**, **Asset List URL**, **Search URL**, and **Post URL**.
6. Correct any URL that is wrong or contains an old security code, and save the document.

![An image variable with External Assets as its source, and the Popup Properties window showing its URL fields](external-assets-variable.png){.screenshot-full}

### Review your Image Conversion Profiles

Skip this section if your Image Conversion Profiles don't use a **Processing URL** or an **Error URL**.

An Image Conversion Profile can contain two URLs of your own: a **Processing URL** and an **Error URL**. Check both in **every profile**.

1. In the BackOffice, go to **Settings**, then select **Image Conversion Profiles** in the **Export Settings** column.
2. Select a profile in the list and find **Processing URL** and **Error URL**. If both are empty, go to the next profile.
3. Compare each URL with the correct URL from the owner of the external system, and correct it if it is wrong.
4. If a URL contains a key, code, token, or password, update the URL with the new one. If you haven't created it yet, **do that in the external system first**.
5. Click **Save Changes**, then test the profile.
6. When it works, revoke the old key, code, token, or password in the external system, if you haven't done so yet.
7. Repeat these steps for every profile in the list.

**If you find a URL you don't recognize,** take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it. Do this before you correct it.

![The Processing URL and Error URL fields of an Image Conversion Profile](image-conversion-profile-urls.png){.screenshot-full}

### Check your Image Transformations for custom commands

Skip this section if you don't use Image Transformations.

!!! warning "Custom commands are no longer available"

    You can no longer use the `custom_command` effect in Image Transformations. GraFx Publisher ignores any custom commands that you already have, so your images can look different. There is no replacement for this effect.

1. In the BackOffice, go to **Settings**, then select **Image Transformations** in the **Document Settings** column.
2. Select each transformation in the list and look for `custom_command` under **Effects**. Existing custom commands may no longer be shown there, so also ask the people who set up your transformations whether they used any.
3. Check the images and documents that use these transformations. If you are not sure which transformations used a custom command, check the images and documents for all of them.

If you have questions, contact [support@chili-publish.com](mailto:support@chili-publish.com).

This is what a custom command looked like before the change:

![An Image Transformation with the custom_command effect selected, showing the commandText field that is no longer available](image-transformations-custom-command.png){.screenshot-full}

### Review your query strings

Skip this section if your integrations don't send data to GraFx Publisher in the URL.

Some integrations send data to GraFx Publisher documents through the query string, which is the part of the URL after the `?`. If any of that data is a credential, such as a password, key, or token, replace it.

It is unlikely that these credentials were affected. We recommend this step as a precaution.

1. Ask your integration teams which data they send to GraFx Publisher in query strings.
2. If the data includes a credential, create a new one in the system it belongs to.
3. Update your integration to use the new credential.
4. Test the integration, then revoke the old credential.

### Review JavaScript actions in your documents

Skip this section if your documents don't use JavaScript actions.

Documents in GraFx Publisher can contain actions that run JavaScript. If your documents use them, review your live documents to make sure that no action calls an external site that you don't recognize.

1. List your live documents that use JavaScript actions.
2. Open each document and read the code of its actions.
3. Look for URLs and for code that sends or loads data. Check that you know every external site it uses.

**If you find something you don't recognize,** take a screenshot, then contact [support@chili-publish.com](mailto:support@chili-publish.com). We will help you check it. Do this before you change it.

**Not sure whether your documents use JavaScript?** Contact [support@chili-publish.com](mailto:support@chili-publish.com). We can tell you whether your documents use JavaScript, and we can check them for you on request.

## Check that everything works

Test before you restart automated jobs or invite users back.

### Documents and assets

- Documents open with the correct fonts and images.
- Documents that use a DataSource or Dynamic Assets Provider show the correct data and images.
- External Assets and External Snippets load in the editor, in each workspace you use. If they don't, check that your [firewall or allowlist](#update-your-firewall-or-allowlist) accepts our new IP addresses.
- Images that use an Image Conversion Profile or an Image Transformation look correct. If they don't, check the [URLs in the profile](#review-your-image-conversion-profiles) and whether the transformation used a [custom command](#check-your-image-transformations-for-custom-commands).
- Workflows that use a Switch Server or the GraFx Publisher app in Enfocus Switch run correctly.

### Output

- Each integration can connect to the API with its new password. If it uses an API key for the **Anonymous** user, [create one with a BackOffice user](#create-an-api-key-with-a-backoffice-user) instead.
- Each integration can do everything it needs to do. If it can connect but some requests fail, [check the rights of its user](#check-the-rights-of-your-integration-users).
- You can generate output in each format you use.
- Your integrations can download the output. If they can't, [check how they get the download URL](#check-how-your-integrations-get-download-urls).

### Portals and embedded editors

- Your own portal or embedded editor loads and saves correctly.

Then restart your automated jobs in small batches, starting with the most important ones.

## Need help?

If you have questions, or are not sure whether a step applies to you, contact us through the [Support Portal](https://mysupport.chili-publish.com/). You can also email [support@chili-publish.com](mailto:support@chili-publish.com).

Include your environment name, the step you are on, and any error message. Never send passwords, client secrets, or API keys by email.

<script src="../filter.js"></script>
