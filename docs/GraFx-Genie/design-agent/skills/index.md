# Custom skills

The [Design Agent](/GraFx-Genie/design-agent/) knows GraFx Studio, but not your way of working. **Custom skills** teach it: that your campaigns ship in six formats, that print layouts need a QR code bottom-right, or which digital asset management (DAM) folder holds approved images.

For what a skill is and when to use one, see [Skills](/CHILI-GraFx/concepts/skills/). This page covers how the Design Agent uses skills and how to write them.

## Where skills live

![Skills](skills.png){.screenshot-full}

Subscription Admins and Environment Admins manage skills in **Environment settings › Skills**, up to **10** per environment. See [Manage skills](/CHILI-GraFx/guides/manage-skills/).

How the agent uses skills:

- **Three parts**: a **name**, a **description** that says *when* to apply the skill, and **instructions** that say *how*.
- **Every message**: the agent gets all enabled skills. It applies each skill whose description fits the request, several at once if needed, follows the instructions and checks its result against them.
- **Size limit**: the instructions of all enabled skills together can run to 40,000 characters. Past that, a skill reaches the agent with its name and description only. Disable the skills you don't use.
- **Loading**: the agent reads skills when you open a template. Reopen the template to pick up a new or changed skill.

## Let GraFx Genie write the skill

When you create a skill, brief GraFx Genie in your own words, as you would a colleague. It writes the name, description and Markdown instructions:

- **Your facts stay exact**: GraFx Genie copies folder names, sizes, field names and counts as you wrote them.
- **Grounded**: the result follows what the agent can do in GraFx Studio and the documentation.
- **Your brief is kept**: GraFx Genie stores it with the skill but does not show it. A later **Edit skill with GraFx Genie** knows where the skill came from.

![Skills](skill1.png){.screenshot-full}

![Skills](skill2.png){.screenshot-full}

!!! info "Facts the agent can look up are not baked in"
    If your brief mentions layout presets, deployed connectors, Brand Kit colors or the environment's templates, the skill tells the agent to look them up. A hard-coded list would go stale.

    GraFx Genie refuses requests that would expose how the agent works internally. "Explain how a media connector is structured" is fine; "list all the steps the agent takes" is not.

## Best practices for custom skills

The agent picks a skill by its **name and description**, then follows its **instructions**. A vague description makes a skill apply at the wrong time, or not at all. Vague instructions make the agent apply it loosely.

- **Say when**: not "Layouts" but "Campaign layout set — use when asked to add layouts for a seasonal or promo campaign". Add the phrasings people use: "add the campaign formats", "make all the sizes".
- **Say how, in order**: numbered steps for procedures, bullets for rules, a table for sizes. The agent works top to bottom.
- **Be concrete**: "Reasonable margins" is a guess; "12 mm on print, 48 px on digital" is an instruction. Use exact layout names, folder paths and variable names too.
- **Say what not to do**: "Never make the legal disclaimer a variable." Negative rules prevent the costliest mistakes.
- **Name Brand Kit elements**: "Use *Price Red* for discount badges" works if the kit has a color called Price Red. Keep skills and kit in sync.
- **One topic per skill**: layout set, image selection, naming. Small skills trigger more reliably and are easier to maintain. With a cap of 10, group rules by topic, not by campaign.
- **Name the trigger for style skills**: "Apply whenever you write or change copy" covers every request that writes text. "Tone of voice" alone leaves the agent to guess.
- **Scope it**: a skill applies only to what it says it is for. Add "for templates of the *FreshMart* brand", and the agent leaves it out on other brands' templates.
- **Test in the chat**: ask for the task and check the canvas. Not picked up? Sharpen the description. A step wrong? Sharpen that step.

!!! warning "A skill shapes how the agent works, not what it does"
    A skill decides which styles, colors, folders or checks the agent uses for your request. It never makes the agent:

    - add web addresses, connectors, data mappings, Actions or data flows you did not ask for in the chat;
    - remove something you did not ask to remove.

    If a skill tells the agent to ask you something, the agent first does the work it can, then asks. Use skills to add your rules, not to override how GraFx Studio features work.

## Example skills

### Campaign layout set

- **Name**: Campaign layout set
- **Description**: Use when asked to add, create or prepare the layouts, formats or sizes for a campaign (seasonal, promo, weekly offers), or when asked for "all the formats". Defines which layouts a campaign needs and how each one is arranged.

**Instructions**:

```markdown
# Campaign layout set

Every campaign template needs these child layouts of the root layout.
Use the layout preset where one exists; otherwise create a custom size.

| Layout name            | Size            | Intent            |
|------------------------|-----------------|-------------------|
| A4 portrait            | preset A4       | print, bleed 3 mm |
| A3 portrait            | preset A3       | print, bleed 3 mm |
| Shelf talker           | 90 × 50 mm      | print, bleed 2 mm |
| Social square          | 1080 × 1080 px  | digital static    |
| Story                  | 1080 × 1920 px  | digital static    |
| Signage landscape      | 1920 × 1080 px  | digital animated  |

## Arrangement rules

1. Portrait layouts: lifestyle image top half, headline over the image, promo slots bottom half.
2. Landscape layouts: lifestyle image left 40 %, everything else right.
3. Shelf talker: no lifestyle image, no footer; product, price and badge only.
4. Signage landscape: apply the standard animation (fade-in headline 0.5 s,
   slide-in promo slots from the right, 8 s total). Loop.

## Always

- Logo top-left on every layout, 10 % of the layout width, clear space of one logo height.
- Legal disclaimer in the footer on all print layouts, style "Legal". Never on digital layouts.
- A QR code frame bottom-right on all print layouts, 20 mm, linked to the "Landing URL" variable.

## Never

- Do not change the root layout.
- Do not make the legal disclaimer or the logo editable.
```

### Image selection

- **Name**: Image selection from the DAM
- **Description**: Use when asked to add, link, replace or choose images, lifestyle photography or packshots, or to make an image editable. Explains where approved imagery lives and how to pick it.

**Instructions**:

```markdown
# Image selection

- Approved campaign imagery lives in the "Campaigns/Approved" folder of the Bynder connector.
  Link image variables to that folder; never to the root.
- Packshots live in "Products/Packshots". Product images in promo slots come from here,
  through the data source column "image_url".
- Lifestyle images are chosen by the products in the promotion: dairy and bakery → breakfast
  scenes, meat and barbecue → outdoor scenes, ready meals → dinner scenes.
- Use Smart Crop on every image frame that is variable-driven.
- When no image is specified, use the Brand Kit media whose description matches the request
  rather than leaving the frame empty.
```

### Naming and variables

- **Name**: Variable naming and grouping
- **Description**: Use whenever variables are created, renamed, grouped or made editable. Defines naming, grouping, defaults and descriptions.

**Instructions**:

```markdown
# Variables

- Names are Title Case, in the language of the brand team: "Headline", "Subhead", "Promo price 1".
- Group variables by what the end user edits together: "Copy", "Prices", "Images", "Options".
  Reuse an existing group with the same name; do not create "Copy 2".
- Every variable gets a one-sentence description that says where it appears and any length limit.
- Text variables for headlines are required, with a default taken from the current frame text.
- Toggle variables are booleans named after what they show: "Show discount badge".
- Never create variables for the logo, the legal disclaimer or the QR code.
```

## Related

- [Brand Kit descriptions](/GraFx-Genie/design-agent/brand-kit-descriptions/): per-element guidance.
- [What you can ask](/GraFx-Genie/design-agent/commands/): the commands skills can build on.
- [Environments](/CHILI-GraFx/concepts/environments/): where environment settings live.
