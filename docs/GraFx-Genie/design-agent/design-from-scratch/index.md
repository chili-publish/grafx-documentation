# Guide: design from scratch with the Design Agent

With a well-described Brand Kit, the [Design Agent](/GraFx-Genie/design-agent/) can design a page from a sentence. The example: a leaflet page for a barbecue promotion and a web banner, both ready for weekly production.

## Before you start

You need a Brand Kit with descriptions, the second of the [three ways to start](/GraFx-Genie/design-agent/#three-ways-to-start). The kit needs:

- **Colors**: described by role (brand, price, text, background).
- **Paragraph styles**: at least headline, body, price and legal copy, each described.
- **Media**: the logo, described per background, and a few lifestyle images described by occasion.
- **Components**: for repeating elements such as a promo slot or a discount badge, described with where they go and which field maps to which variable.

The [grocery retail example](/GraFx-Genie/design-agent/brand-kit-descriptions/#example-a-grocery-retail-kit) is exactly this kit. Optionally, add [custom skills](/GraFx-Genie/design-agent/skills/) for your campaign formats and arrangement rules.

Then:

1. Create a new template in GraFx Studio.
2. [Import the Brand Kit](/GraFx-Studio/guides/brandkits/#import-a-brand-kit).
3. Open the Design Agent (GraFx Genie button, bottom of the left sidebar).

If you skip step 2, the agent proposes the environment's Brand Kit that fits your request, and applies it when you agree.

## 1. Describe the page

> Create a leaflet page for a barbecue promotion, A4 portrait with 3 mm bleed, with five promo slots, a lifestyle image in the background, a headline at the top and a footer with the disclaimer. Users must be able to edit all elements.

The line under your message shows progress: the agent reads the kit, designs frame by frame, then checks and corrects the result.

The result is a regular GraFx Studio layout:

- **Image**: the lifestyle asset whose description matched "meat" or "barbecue".
- **Text**: the headline in the *Headline* style, the disclaimer in *Legal* in the footer.
- **Logo and promo slots**: the logo in a top corner, five *Promo slot* component frames in a grid.
- **Variables**: text and image variables for everything you asked to be editable.
- **Finish**: copyfitting on text frames, backgrounds out to the bleed.

The reply names the page, such as "an A4 leaflet page, 210 × 297 mm, a print layout with a 3 mm bleed".

![Design from Scratch1](design1.png){.screenshot}

![Design from Scratch1](design2.png){.screenshot-full}

How the agent handles size and missing images:

- **Layout**: the agent designs on the selected layout. If you ask for another size or intent, it changes the layout first.
- **No size given**: it uses your environment's preset for a named format, or a size that suits the piece.
- **No matching photo**: it leaves an empty, named image frame and says so in the reply.

## 2. Iterate in conversation

Each follow-up is a new turn, and you can undo what it changed:

> Add the brand logo top-left.

> Make the headline two lines maximum and move the promo slots down by 10 mm.

> Use the barbecue lifestyle image instead.

> Add a discount badge on the first promo slot.

Check the canvas after each one:

- **Not what you meant**: press ++ctrl+z++ and rephrase.
- **Nearly right**: drag it into place. The agent rereads the template every turn, so it works from your changes.
- **General feedback**: for "make it look better", the agent looks at the layout, says what it will fix, and fixes it.

## 3. Add a second format

> Add a vertical web banner, 300 × 600 px, digital static, with only one promo slot and without the lifestyle image.

The agent adds a layout with that size and intent next to the selected one. It keeps what fits (logo, headline, one promo slot) and hides the rest on that layout; hidden frames stay in the template. For another arrangement, ask: "stack everything, logo on top".

## 4. Prepare for production

> Connect this template to the *Weekly offers* data source and match the columns to the variables.

The agent:

- uses your environment's data connector, or asks which one when there are several;
- asks for any setting it needs, such as the address of the sheet;
- matches columns to variables by name, and asks whether to create variables for columns without a matching variable.

Switch to Run Mode to step through records. The template now serves two teams:

- **Brand team**: produces the weekly leaflet page and banners in batch.
- **Field marketers**: make their own banners in [GraFx Experience](/GraFx-Experience/), on-brand because every element came from the kit.

## Making it repeatable

Results vary most when you design from scratch: the agent designs, instead of following a layout you drew. To narrow the variation:

- **Describe the structure, not just the content**: "Five promo slots in a 2-column grid in the bottom 60 % of the page, headline in the top 15 %, image behind everything" leaves less to interpret than "a leaflet page".
- **Put standard page structures in a skill**: with a "Leaflet page structure" [custom skill](/GraFx-Genie/design-agent/skills/) (grid, margins, order of elements), the brief "create a leaflet page for the bakery promotion" follows that structure, without describing it in each brief.

## Related

- [Prepare your template](/GraFx-Genie/design-agent/template-setup/#set-up-for-designing-from-scratch)
- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/)
- [What you can ask](/GraFx-Genie/design-agent/commands/#generate-a-design)
