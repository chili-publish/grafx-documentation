# Page components

Page components are the blocks you place on a page in **GraFx Portal Builder**: text, images, colors, cards, buttons, embeds, and more. Use them to build brand guidelines, onboarding content, or any other page in a space.

You can add page components to blank pages and to pages made from a [brand template](/GraFx-Experience/admin/brand-templates/). Extension pages don't take page components. See [Page types](/GraFx-Experience/admin/pages/#page-types).

## Add a page component

1. Open a blank page in the [page editor](/GraFx-Experience/admin/pages/#page-editor).
2. Place the cursor on an empty line.
3. Click the **Add** icon that appears on the left.
4. Pick a page component, or start typing to add a paragraph.

Some page components, such as **Image**, **Color**, and **Embedded video**, open a dialog when you add them. After you place a component, use the settings bar below it for the options of that one instance.

## Style page components per space

Click **Edit components** in the page editor toolbar to set the default look of each page component: fonts, colors, spacing, and more. The styling applies to every page in the space. Each space has its own styling, so a change in one space doesn't affect another.

Three settings only exist here, because they style the space rather than a component on a page:

| Setting | What it styles |
|---|---|
| **Page background** | Background color of every page in the space. Light colors read best |
| **Main navigation bar** | The top navigation: bar size and color, logo and logo size, links and buttons in default and hover state, and the alignment of the menu items (**Left**, **Center**, or **Right**). The active page uses the hover color |
| **Submenu navigation** | The dropdown menus for pages inside folders: background, buttons, borders, and links in default and hover state |

Every page component below has its default style here too.

## Text

| Component | What it is |
|---|---|
| **Paragraph** | Body text |
| **Headline 1–6** | Six heading levels |
| **Lead text** | Introduction or emphasis between paragraphs, styled apart from body text |
| **Quote** | A pull quote |
| **Ordered list**, **Unordered list** | Numbered and bullet lists |

Click an empty line and type, or add the component from the **Add** menu.

In **Edit components**, set the typography, color, and size of each text component, and its top and bottom margin. The margins control the space between text blocks, for example to remove a large gap or to center a title in a banner. Lists use the paragraph text style, with their own line height, indentation, list marker, and margins.

Tip: on a colored banner, **Headline 5** or **Headline 6** often gives the best contrast.

## Layout and structure

| Component | What it is |
|---|---|
| **Layout** | Columns that hold other page components side by side |
| **Banner** | An edge-to-edge container for other page components, for hero areas, footers, or highlighted bands |
| **Slider** | A set of slides that rotate, each working like a banner. See [Slider](#slider) |
| **Divider** | A horizontal line between sections |

### Layout

- Set the vertical alignment per column.
- Columns stack on small screens. When the order matters, put related content in a Layout of its own.
- A Layout can't hold another Layout.
- To add the next component below the row, use **add content after**, the first icon in the Layout settings.

### Banner

- Set the default background color and height in **Edit components**. Press **Enter** inside a banner to make that one banner taller.
- In the settings bar of a banner, set the background image size (**Cover** fills the banner, **Contain** fits the image inside it), make the background image transparent, and set the content edge to edge.
- Animated GIFs work as banner images.

### Divider

Set the line color and size in **Edit components**.

## Images, cards, and colors

| Component | What it is |
|---|---|
| **Image** | A picture, drawing, or icon, with an optional caption and link |
| **Card** | A visual link with an image, title, and subtitle |
| **Color** | Color swatches with a name and values per color system |

### Image

You pick images with the image picker. Where it looks for images, and how images are resized for the page, is explained in [Images in CMS pages](/GraFx-Experience/admin/branding/#images-in-cms-pages).

In **Edit components**, set the default corner radius and caption style. Per image, use the settings bar to turn on zoom on click, add a link, and show or hide the caption and its spacing.

### Card

A card links to a page, a folder, or a URL. In **Edit components**, set the card background, text panel background, corner radius, and the title and subtitle styles, including hover. Per card, you can hide the title, the subtitle, or the whole text box.

- When cards in a row have text of different lengths, their heights differ. Turn on **Full height** on the card and set the column's vertical alignment to **Stretched**.
- For small cards, use a four-column Layout.

### Color

Each swatch shows a color name with its values per color system, such as RGB, CMYK, PMS, and HEX. You add the values when you place the component. Up to four swatches fit in a row, and you reorder them with their drag handles. To put text between groups of colors, use a separate Color component for each group.

## Buttons and links

| Component | What it is |
|---|---|
| **Primary button**, **Secondary button** | A button with a link, for recurring calls to action such as *Download our logo* |
| **Links** | Inline links in text |

In **Edit components**, set the button color, roundness, and text style, and the link color and underline in default and hover state. Links use the paragraph text style.

Use the **link** icon to add a link to text, images, buttons, cards, or slides:

| Link type | Opens |
|---|---|
| **URL** | An outside website |
| **Page** | Another page in the space |
| **Folder** | The first available page in a folder |
| **E-mail** | A new email to the address |
| **File** | A downloadable file |

- Open links to outside websites in a new tab.
- To link to a heading on a page, hover the heading and copy its anchor link.

## Embeds

| Component | What it shows |
|---|---|
| **Embedded video** | A video from Vimeo, YouTube, or Dailymotion |
| **Embedded Figma** | A Figma design |
| **Embedded Storybook** | A Storybook project |
| **Embedded iframe** | Any website or web app that allows embedding |

Paste the URL when you add the component. In **Edit components**, set the top and bottom spacing of each embed.

For Figma and Storybook, the sharing settings in those tools decide who sees the content. Users without access see an empty frame.

### Embedded iframe

Use an iframe to embed a third-party tool, a dashboard, or a partner portal by its URL, without building an extension.

1. Open a blank page in the page editor.
2. Place the cursor on an empty line and click **Add**.
3. Select **Embedded iframe**.
4. Paste the full URL, including `https://`.
5. Click **Save & Publish**.

!!! warning "The site must allow embedding"
    If the site sends `X-Frame-Options` or Content Security Policy headers that block frames, the iframe stays empty. Some sites only allow embedding from specific domains. Check the page after you publish it.

!!! tip "Iframe or extension page"
    An iframe shows one URL. When an extension offers a widget with its own **Configure** settings, use its [extension page](/GraFx-Experience/admin/pages/#extension-pages) instead.

## GraFx components

When the [CHILI GraFx extension](/GraFx-Experience/concepts/chili-grafx-extension/) is enabled, three more page components bring design systems onto a page:

| Component | What users do with it |
|---|---|
| **GraFx Content Exploration** | Browse templates and collections, start projects, and pick layouts. See [Configure the campaigns page](/GraFx-Experience/guides/configure-campaigns-page/) |
| **GraFx Projects** | Browse, filter, edit, and download their projects |
| **GraFx Production Output** | View production outputs and their status |

Put each one on its own page in the navigation, for example **Campaigns**, **Projects**, and **Production output**. The page names are up to you.

### GraFx Projects settings

The **GraFx Projects** component shows users their saved projects, with filters and actions such as edit and download, depending on their permissions. Open its settings in the page editor:

| Setting | Description |
|---|---|
| **Filter fields** | The fields users can filter on. Only fields marked **Used on project** are listed |
| **Field visibility** | The fields shown on project cards, for example region or output type |
| **Show All projects** | When on, users with permission see the **All projects** tab, with projects from other users in the organization. When off, users only see **My projects** and **Downloads** |

Projects take their field values from the template they were created from. See [Fields](/GraFx-Experience/concepts/fields/).

Turn **Show All projects** on where managers or admins need to see across the organization, and off in spaces where users should only see their own work, such as a self-service marketing portal. Users without permission to see other people's projects never get **All projects**, whatever this setting says.

### GraFx Production Output

Use the **GraFx Production Output** component where users or printers follow the files sent to production. They can filter outputs by status and download finished files when they have permission.

## Slider

A slider shows a set of slides that rotate on a timer or on demand. Users move through them with the previous and next arrows and the pagination dots. Each slide works like a [banner](#banner), with its own background, content, and optional link.

Add a slider like any other page component. A new slider starts with a few default slides, so you see content on the canvas right away.

### Manage slides

Click the slider on the canvas to select it. A toolbar appears:

| Action | What it does |
|---|---|
| **Insert after** | Adds an empty line after the slider |
| **Settings** | Opens the settings of the current slide |
| **Duplicate** | Copies the current slide with its content, and selects the copy |
| **Delete** | Removes the current slide. Not available when only one slide is left |

Below the canvas, the slides strip shows every slide as a thumbnail. From the strip you can:

- Drag a thumbnail to reorder the slides
- Add a slide with **+ Add slide**
- Delete a slide, as long as one remains
- Click a thumbnail to select its slide
- Open the **Slider settings** with the gear button

Click outside the slider to close the toolbar, the strip, and any open settings.

### Slider settings

| Setting | Options | What it does |
|---|---|---|
| **Transition** | Slide, Fade, None | How one slide replaces the next |
| **Direction** | Horizontal, Vertical | The direction slides move, for the **Slide** transition only |
| **Autoplay** | On, Off | Moves to the next slide on a timer |
| **Interval** | Milliseconds, default 5000, minimum 500 | How long each slide shows, when **Autoplay** is on |
| **Loop** | On, Off | When on, the last slide leads back to the first. When off, navigation stops at the ends |
| **Edge-to-edge** | On, Off | When on, the slider spans the full width of the screen instead of the page content |

Changes show in the editor straight away.

### Slide settings

Open a slide's **Settings**, or select its thumbnail. The settings have two tabs:

- **Background**: background color and opacity, an optional background image with position and size, and edge to edge. These are the same settings as for a banner.
- **Link**: turn a link on or off, pick the [link type](#buttons-and-links) and its target, and choose whether it opens in a new tab. When a link is on, clicking the slide on the published page follows it.

### Slide content

With a slide selected, use **Add** to place content on its background: headlines, text, images, cards, buttons, layouts, dividers, and embeds. Each slide keeps its own content, and duplicating a slide duplicates its content.

A slide follows the same rules as a banner: it can't hold a banner or another slider.

!!! note "Fewer components inside banners and slides"
    Inside a banner or a slide, the **Add** menu doesn't offer the GraFx components or some of the embeds.

## Keep logos sharp

Logos in the main navigation bar or on a page can look blurry on high-resolution screens when the file is smaller than the space it fills. The browser then scales it up, and quality drops.

- **Use SVG where you can.** An SVG file has no fixed pixel grid, so it stays sharp at any size. Export it from a vector tool such as Adobe Illustrator, Figma, or Sketch.
- **Otherwise, export PNG at least twice the display size.** Export from a vector source or from a much larger master file. Don't rely on the browser to enlarge a small image.
