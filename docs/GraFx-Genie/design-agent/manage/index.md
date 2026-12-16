# Availability and usage

## Availability

The [Design Agent](/GraFx-Genie/design-agent/) is available to users with a Template Designer seat, in the GraFx Studio template and component workspace. It is part of the product, not a [GraFx Labs](/CHILI-GraFx/concepts/grafx-labs/) experiment. See [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/).

## Requirements

The Design Agent needs **GraFx Studio 1.48 or later**. An environment set to **Latest** has it; an environment pinned to an older version does not. See [Manage environment version](/CHILI-GraFx/guides/manage-environment-version/).

When the chat can't work with the template, it says why:

| Message | What to do |
|---|---|
| *GraFx Genie only works with a workspace version of 1.48 or above.* | Ask an Environment Admin to move the environment to GraFx Studio 1.48 or later, or to **Latest**. |
| *GraFx Genie can't load Studio's API right now, try again in a minute.* | Wait a minute and send your message again. |

## Opt out per environment

You can switch the Design Agent off for an environment that should not use artificial intelligence (AI) features. Only Subscription Admins and Environment Admins can do this, see [roles](/CHILI-GraFx/users/roles/).

1. Open the environment's **Environment settings**.
2. Go to **AI opt-out**.
3. Under **GraFx Genie**, switch **Design agent** off.

![The AI opt-out page with two cards: GraFx Labs with its toggle, and GraFx Genie with the Design agent toggle](ai-opt-out.png){.screenshot-full}

- **Default**: the toggle is on.
- **When off**: the Design Agent no longer appears for any user in that environment, in the template and the component workspace.
- **Other AI features**: the **GraFx Labs** toggle on the same page is independent. Neither toggle affects GraFx Genie Vision (Smart Crop) or GraFx Genie for Actions.

## Who can use it

- **Use the chat**: users with a Template Designer seat.
- **Manage custom skills**: Subscription Admins and Environment Admins, in **Environment settings › Skills**. See [Manage skills](/CHILI-GraFx/guides/manage-skills/) and [custom skills](/GraFx-Genie/design-agent/skills/).
- **Manage Brand Kit descriptions**: anyone who can edit the Brand Kit in GraFx Brand Kits. See [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/).

## Usage

AI calls count against the fair-use allowance of your subscription tier. The platform does not show a usage report; your Account Manager can tell you where you stand.
