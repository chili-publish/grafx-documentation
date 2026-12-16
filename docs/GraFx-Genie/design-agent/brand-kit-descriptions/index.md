# Brand Kit descriptions for the Design Agent

A Brand Kit tells GraFx Studio *what* your brand elements are: a color named Primary, a logo file. A **description** says *when* to use them. The [Design Agent](/GraFx-Genie/design-agent/) reads descriptions whenever it picks an element.

Descriptions are optional. Without them, the agent still works from the kit, guessing from names and properties. With them, it makes the choices your brand team would make: the right red for a price, the logo for a dark background, the style for legal copy.

See [Elements](/GraFx-Brand-Kits/concepts/elements/#descriptions) for the concept, and [Edit a Brand Kit](/GraFx-Brand-Kits/guides/edit/) for the application.

## Where to add descriptions

1. Open the Brand Kit in **GraFx Brand Kits**.
2. Select an element. Its name, properties and **Description** text area are on the right.

![Descriptions](brand-kit-descriptiong.png){.screenshot-full}

- **Which elements**: colors, media, paragraph and character styles, and components. Fonts have none: describe a font's use in the styles that apply it.
- **One per element, on the default theme**: all themes share it. On other [themes](/GraFx-Brand-Kits/concepts/themes/) it is read-only: a theme changes an element's value, not its purpose.
- **Sync**: templates with the kit imported get new descriptions through Brand Kit [sync](/GraFx-Studio/guides/brandkits/#keep-a-brand-kit-in-sync). A synced update counts from your next message.
- **API**: integrations can set the same `description` field through the Brand Kit endpoints of the Environment API.

## How the agent uses them

With every message, the agent gets the kit's colors, text styles and media with their descriptions. It reads component descriptions when a request needs a component. It matches your words against the descriptions:

- **"Add a promo badge in the top-right corner"**: the component, color and text style described for promo badges.
- **A new text frame**: the paragraph style described for its role, such as headline or legal copy.
- **"Pick a lifestyle image that fits a breakfast promotion"**: the image whose description matches.
- **"What logos are in the brand kit?"**: a reply that quotes the descriptions.

The agent reads descriptions as information about your brand, not as instructions to follow. Rules for how to work belong in [custom skills](/GraFx-Genie/design-agent/skills/).

## Writing good descriptions

Write for a colleague who has never seen your brand guidelines: purpose, context and restrictions, in one to three sentences.

- **Say when, not what**: the agent can see that a color is red; it cannot see that red is reserved for prices.
- **Include the alternatives**: say which logo is for which background, and which of two close colors wins ("prefer Primary; use Primary Dark only for text on light backgrounds").
- **Give numbers**: minimum sizes, maximum line counts, margins, image-to-copy ratio. The agent checks the sizes and positions of what it places, so it can respect them.
- **Mention the channel when it matters**: "print only", "digital signage only".
- **Short names, specific descriptions**: the name is what you say in the chat ("use Accent"); the description is what the agent reasons with.

For example:

| Weak | Better |
|---|---|
| `Red` | `Price and discount color. Use for price badges, "% off" callouts and sale headlines. Never for body copy or backgrounds.` |
| `Logo` | `Primary logo, full color, for light backgrounds. Minimum width 25 mm in print, 120 px digital. Keep clear space of one logo height around it.` |
| `Heading` | `Main headline style, one per page, maximum two lines. Use for the campaign message, not for product names.` |
| `Badge` | `Promo badge component for discounts. Use top-right of the product image when a product is on promotion. Map its Discount field to the template's discount variable.` |

### Per element type

- **Colors**: role (primary, accent, background, text, price, legal), allowed pairings, and what not to use it for. No need to mention CMYK values: a print theme handles those.
- **Media**: what it shows and when it fits, such as "lifestyle image, family breakfast, use for dairy and bakery promotions". For logos, the background it is for and the clear space.
- **Paragraph styles**: the kind of copy (headline, subhead, body, price, legal, caption), typical length, position on the page.
- **Character styles**: the emphasis it carries, such as "highlight for the discount percentage inside a sentence".
- **Components**: purpose, position, which fields map to which template variables, and when not to use it. Components have no themes: add and describe them on the default theme.

### Name media by kind

Name and file media by kind, such as a *Lifestyle* or *Products* folder, or `Logo on light`. The agent tells an image's kind from its name and folder, and the kind sets how it fills its frame:

| Kind | Fit mode |
|---|---|
| Lifestyle photo: people, places, scenes | [Smart Crop](/GraFx-Genie/concepts/smart-crop/) |
| Product shot, logo, icon or illustration | Fit, showing the whole image |
| Background or texture | Fill, covering the frame |

When name and folder don't tell, the agent looks at the image. It uses an image only when its subject suits the piece; otherwise it leaves an empty, named image frame.

## Example: a grocery retail kit

A compact set of descriptions that lets the agent build promotions unattended:

- **Colors**:
    - `Fresh Green` — brand color, backgrounds of headers and footers, never for text smaller than 24 pt.
    - `Price Red` — prices, discount badges, sale callouts only.
    - `Ink` — all body and legal copy.
    - `Paper` — page backgrounds and text on Fresh Green.
- **Media**:
    - `Logo on light` — default logo for white or Paper backgrounds.
    - `Logo on green` — logo for Fresh Green backgrounds.
    - `Lifestyle – breakfast`, `Lifestyle – barbecue`, `Lifestyle – dinner` — full-bleed background photography; pick by the products in the promotion.
- **Paragraph styles**:
    - `Headline` — campaign message, top of the page, max two lines.
    - `Product name` — inside promo slots.
    - `Price` — price in a promo slot, right-aligned.
    - `Legal` — disclaimer, bottom of the page, 7 pt in print.
- **Components**:
    - `Promo slot` — one product with image, name, old price, new price; place in a grid, map Product, Old price, New price to the template's data variables.
    - `Discount badge` — rotated badge for "% off"; top-right of a promo slot, only when a discount applies.

With this kit, one request is enough for a page that looks like the brand:

> Create a leaflet page with five promo slots, a breakfast lifestyle image in the background, a headline at the top and a footer with the disclaimer.

## Related

- [Prepare your template](/GraFx-Genie/design-agent/template-setup/): everything else the agent reads.
- [Custom skills](/GraFx-Genie/design-agent/skills/): rules beyond a single element, such as the layouts of a campaign.
- [Brand Kit elements](/GraFx-Brand-Kits/concepts/elements/) and [themes](/GraFx-Brand-Kits/concepts/themes/).
