# Connect a DAM

GraFx Experience is DAM-agnostic. It works with the digital asset management (DAM) system you already use, through a media connector in your CHILI GraFx environment. Your DAM stays the system of record: assets, metadata, and rights stay where they are.

This guide explains how a DAM reaches the portal, and how to set it up.

## Where users meet your assets

| Where | What it uses |
|---|---|
| **Image variables in a project** | The media connectors used by the Design System, set up in GraFx Studio |
| **Images on portal pages** | The image picker of the page editor, which browses the default media connector of your CHILI GraFx environment. See [Images in CMS pages](/GraFx-Experience/admin/branding/#images-in-cms-pages) |

## Before you start

- The CHILI GraFx extension is connected to your CHILI GraFx environment. See [Connect to CHILI GraFx](/GraFx-Experience/guides/connect-to-chili-grafx/).
- A media connector exists for your DAM. See [Media connectors](/GraFx-Studio/concepts/connectors-media/).

## Step 1: Install the connector

In your CHILI GraFx environment, install the media connector for your DAM from the Connector Hub. See [Install a connector through the Connector Hub](/GraFx-Studio/guides/connector-hub/).

## Step 2: Configure the connector

Enter the connector's configuration and authentication. Each connector has its own page with the settings it needs, for example which part of the DAM it shows. See [Connectors](/GraFx-Studio/concepts/connectors/).

## Step 3: Use the connector in your Design Systems

Template designers choose the connector for image variables in GraFx Studio. Users then pick images from your DAM when they edit a project in the portal, within what the template allows.

## Step 4: Make it the default (optional)

Each media connector type has one default connector, which is used unless a template specifies another. GraFx Media is the default until you change it. Make your DAM connector the default when templates and the page image picker should use it without extra setup. See [Set a default connector](/GraFx-Studio/guides/connector-hub/#set-a-default-connector).

## Content from other systems

To show other content in the portal, such as finished videos or brochures from another system, use an extension. See [Extensions](/GraFx-Experience/concepts/extensions/).
