# Media Connector for Canto

:fontawesome-regular-square: Built-in  
:fontawesome-regular-square: Built by CHILI publish  
:fontawesome-regular-square-check: Third Party

[See Connector Types](/GraFx-Studio/concepts/connectors/#types-of-connectors)

## Solution vendor website

See [Canto's website](https://www.canto.com/product/)

## Installation

The installation is done by enabling the Canto connector on the environment.

[See Installation Through Connector Hub](/GraFx-Studio/guides/connector-hub/)

## Canto Configuration 

Consult your [Canto documentation](https://support.canto.com/hc/en-us/articles/23002535539601-Generating-API-Keys) or Canto System Admin to obtain the correct values for the fields.

## CHILI GraFx Connector Configuration 

From the overview of Environments, click on "Settings" on the right to your environment, where you want to install or configure the Connector.

![The My environments list, with a red arrow on the Settings button of the production environment row](sch13.jpg){.screenshot-full}

Then click the installed Connector to access the configuration.

![The environment's Connectors list, with an arrow pointing at the Canto row of type Media](sch12.png){.screenshot-full}

### Configuration

Your instance of the Connector needs to know which Canto instance it should communicate with and how to authenticate.

![The Canto connector's Configuration tab, with a baseURL and the allowed domain *.canto.global](sch01.png){.screenshot-full}

**baseURL**

Your Canto System Administrator will provide you with this information.

For example

```html
https://[your-domain].canto.global
```

**Proxy settings**

CHILI GraFx needs to know what domains are allowed to process

For example

```html
*.canto.global
```

!!! note "Does your system redirect to another address?"

    If images don't load, ask your system administrator whether the system redirects to a storage or CDN address. Add that address to the allowed domains too. See [Allowed domains](/GraFx-Studio/guides/connector-hub/#allowed-domains).

### Authentication

![Authentication tab set to OAuth 2.0 Client Credentials, with the Canto token endpoint filled in](sch02.png){.screenshot-full}

Select your type of authentication:

**Server and Browser:** OAuth 2.0 Client Credentials

- **Client ID** and **Client Secret**: These are [customer-specific credentials](https://support.canto.com/hc/en-us/articles/23002535539601-Generating-API-Keys#How-to-generate-API-keys) provided by the Canto Admin.
- **Token Endpoint**:  
```html
https://oauth.canto.global/oauth/api/oauth2/compatible/token
```

- **Scope**: Consult your Canto Admin to determine the appropriate scope.

Consult your Canto System Admin for assistance in configuring these fields.

## Using Assets from Your Canto Dam

### Place Assets in Your Template

- Select the Canto Connector.

![The Resources icon at the bottom of the GraFx Studio toolbar, with its tooltip showing](sch07.png){.screenshot-full}

![The open Resources panel, where Media sits alongside Data source and Barcodes](sch08.png){.screenshot-full}

![The media browser's connector switcher, with Canto ticked above GraFx Media](sch09.png){.screenshot-full}

### Image Variables

When using [image variables](/GraFx-Studio/guides/template-variables/assign/#assign-template-variable-to-image-frame), you will see the same grid of assets when selecting an image, except is you have set configuration options (see below).

![The Media dialog showing CHILLtronics phone and tablet assets from Canto, next to the variable's Configuration options](var01.png){.screenshot-full}

### Metadata mapping

See [Concept of metadata mapping](/GraFx-Studio/concepts/connectors-media/#concept-2-making-assets-available-and-exposing-metadata) for more details

![Arrows pointing at the link tab and the Metadata mapping section of an image variable connected to Canto](var02.png){.screenshot}

### Configuration Options

![Canto configuration options: Folder View, Keyword filter, Tag filter, Album filter and the approval toggles](var03.png){.screenshot}

To filter the assets suggested to template users, you can use several methods.

#### Folder View

When set to True, Keyword and tag will be ignored, and you'll be able to browse through the assets as you would browse through folders.

#### Keyword filter

When set, this keyword will be used to filte matching assets.

#### Tag filter

When set, this tag will be used to filte matching assets.

#### Album filter

When set, only assets from that album will be presented. 

!!! important "Use the ID"
    For the Album filter, you need to set the album ID.  
    You'll find the ID in the URL when browsing your albums in Canto.  
    
    ![A Canto album URL with the album ID after /album/ boxed in red](var04.png){.screenshot}

#### Only show approved

When set to True, this will filter out all the non-approved assets.

#### Fail Loading and Output if not approved

Imagine the scenario where you used an approved asset before. And since the last use of the template, the used asset has been set to "not approved".

When this option is set, the loading, and also the output from GraFx Studio will fail. This helps to avoid outputting non approved assets.