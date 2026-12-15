# Availability and usage

## Availability

The [Design Agent](/GraFx-Genie/design-agent/) is available in the GraFx Studio template and component workspace, to users with a Template Designer seat. For which features the agent supports, see [what the Design Agent supports](/GraFx-Genie/design-agent/capabilities/). The Design Agent is part of the product, not a [GraFx Labs](/CHILI-GraFx/concepts/grafx-labs/) experiment.

## Requirements

The Design Agent needs GraFx Studio version 1.48 or later. An environment set to **Latest** has it; an environment pinned to an older version does not. See [Manage environment version](/CHILI-GraFx/guides/manage-environment-version/). When the chat can't work with the template, it says why:

| Message | What to do |
|---|---|
| *GraFx Genie only works with a workspace version of 1.48 or above.* | The environment is pinned to an older GraFx Studio version. Ask an Environment Admin to move it to 1.48 or later, or to **Latest**. |
| *GraFx Genie can't load Studio's API right now, try again in a minute.* | Wait a minute and send your message again. |

## Opt out per environment

Organizations that do not want AI features in a given environment can switch the Design Agent off.

1. Open the environment's **Environment settings**.
2. Go to **AI opt-out**.
3. Under **GraFx Genie**, switch **Design agent** off.

![The AI opt-out page with two cards: GraFx Labs with its toggle, and GraFx Genie with the Design agent toggle](ai-opt-out.png){.screenshot-full}

The toggle is on by default. When it is off, the Design Agent is hidden for every user in that environment, in the template and the component workspace. The same page holds the **GraFx Labs** toggle; the two are independent. GraFx Genie Vision (Smart Crop) and GraFx Genie for Actions are not affected by either toggle.

Only Subscription Admins and Environment Admins can change the opt-out, see [roles](/CHILI-GraFx/users/roles/).

## Who can use it

- **Use the chat:** anyone who can open a template in the GraFx Studio workspace, that is, users with a Template Designer seat.
- **Manage custom skills:** Subscription Admins and Environment Admins, in **Environment settings › Skills**. See [Manage skills](/CHILI-GraFx/guides/manage-skills/) and [custom skills](/GraFx-Genie/design-agent/skills/).
- **Manage Brand Kit descriptions:** anyone who can edit the Brand Kit in GraFx Brand Kits. See [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/).

## Usage

AI calls count against the fair-use allowance of your subscription tier. There is no usage report in the Platform UI; your Account Manager can tell you where you stand.
