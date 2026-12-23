# GraFx Studio Exporter for Adobe® InDesign®

## Introduction

The InDesign Conversion Plugin allows you to export documents from Adobe® InDesign® and import them into **GraFx Studio**  
This process lets you automate the creation of design variants by leveraging GraFx Studio’s powerful smart template features  
While InDesign® remains a great starting point for creative design, GraFx Studio excels at automation and multi-channel output

## Elements of the conversion

- GraFx Studio Exporter (Adobe® InDesign® plugin)  
- Importer in GraFx Studio

## How to install the plugin

### Download the plugin

Get the latest plugin from the [GraFx Studio plugin downloads](/GraFx-Studio/convert/downloads/) page.

### Install the plugin

   - Locate the `GraFxStudioExporter_InDesign_x.y.z.ccx` file (x.y.z being the version)  
   - Double-click the CCX file  
   - Follow the steps to install the plugin in Adobe® InDesign®

## How to convert a document

### Prepare your InDesign® document

   - Open the Adobe® InDesign® document you want to export  
   - Make sure the pdf settings last used do not have crop marks, bleed etc.  

The plugin uses these settings when it converts images on conversion. The [High Quality Print] is used by default.

![InDesign File menu showing Adobe PDF Presets submenu with CHILI Correct highlighted](convert22.png){.screenshot}

Make sure bleed (and other) marks are turned off in these settings.

![Export Adobe PDF dialog showing Marks and Bleeds tab with all marks unchecked and bleed set to 0mm](convert23.png){.screenshot}

Otherwise the images in the conversion will have the marks on them which more than likely would not be desirable.

![Example showing an exported image with unwanted crop marks and bleed marks visible around the content](convert24.png){.screenshot}

   - Ensure all assets are properly linked  

Example: `Blue.png` is missing

![Adobe InDesign Links panel showing Blue.png with a Missing status in the Link Info section](convert17.png){.screenshot}

All assets are linked correctly

![Adobe InDesign Links panel with all three image assets — Blue.png, CHILL Transparent.png, and CHILLtronics C15 Pro.png — properly linked](convert18.png){.screenshot}

### Export to GraFx Studio

   - Go to **Plugins > CHILI GraFx plugins > GraFx Studio Exporter**  
   ![Adobe InDesign Plug-Ins menu showing the CHILI GraFx plugins submenu with the GraFx Studio Exporter option highlighted](convert01.png){.screenshot}

   - Run preflight to avoid conversion issues  
   ![GraFx Studio Exporter panel with the message "Run preflight to identify issues before exporting" and a Run preflight button](convert03.png){.screenshot}  
   ![GraFx Studio Exporter panel after preflight showing "No errors or warnings found", with Run again and Continue buttons](convert04.png){.screenshot}

Example of a potential issue: Frame stroke type not supported  
You can choose to ignore, or export the object to a PDF asset and place it as an asset

![The Adobe InDesign Stroke panel set to a Triple stroke type, beside the preflight warning it raises](convert19.png){.screenshot-full}

   - Choose a destination folder and click **Export**  
     Required only once, can be changed at any moment  
   - Choose the page to be exported  
   - Choose **All pages** to export all the pages

!!! note "Limitations"
    Exported pages must have the same size
    
    Users can skip differently sized pages or convert them to match the first page
    
    A maximum of 50 pages can be exported, with any additional pages excluded

![GraFx Studio Exporter export screen with Folder path, Choose folder button, an Export page dropdown set to 1, and Back to preflight / Export buttons](convert20.png){.screenshot}

   - Choose your layout <a id="alt-layouts"></a>  

Adobe® InDesign® supports alternate layouts (per page)  
The GraFx Studio exporter allows you to choose which page and alternate layout to export  

Choose your alternate layout, and this layout will be in the exporter file

![Adobe InDesign Pages panel showing alternate layouts A4 V (vertical) and A4 H (horizontal) for the same page](alt2.png){.screenshot}  
![GraFx Studio Exporter page-selection dropdown open, listing All pages and individual pages grouped under each alternate layout (A4 V and A4 H)](alt1.png){.screenshot}

   - The plugin creates a `.zip` file containing the document and all necessary assets  
   ![macOS Finder dialog showing the exported 1_CHILLtronicsAd.zip in the Exports folder, ready to select](convert07.png){.screenshot-full}

!!! info "What's in the zip file?"
    ![Contents of the exported zip: an assets folder with PDF fallbacks, a document.json file, a GraFx_Studio_Exporter.log file, and the inner 1_CHILLtronicsAd.zip](convert21.png){.screenshot}  
    - A log file with info about the plugin version, the Adobe app version, current date, and plugin warnings or errors caught during the document preflight or export  
    - The log file is named `GraFx_Studio_Exporter.log` and covers the latest preflight and export only  
    - The zip file name format: `<selected_page>_<document_name>(<optional_duplicate_copy_version>).zip`

### Import into GraFx Studio

   - Open **[GraFx Studio](https://chiligrafx.com/)**  
   - Go to **Templates > Import .ZIP** and select the exported `.zip` file  
   ![GraFx Studio Templates page with Import .ZIP and Create template buttons in the top right](convert06.png){.screenshot-full}  
   ![macOS Finder dialog showing the exported 1_CHILLtronicsAd.zip ready to select](convert07.png){.screenshot}

   - Name the template and locate the folder for the assets  
   ![Import file modal in GraFx Studio with Template name "CHILLtronics Ad" and Assets destination folder "/Test"](convert09.png){.screenshot}

   - You can follow the progress in the top right-hand corner  
   ![Progress indicator in GraFx Studio showing 1_CHILLtronicsAd.zip uploaded successfully](convert10.png){.screenshot}

   - Your InDesign® document is now ready for automation in GraFx Studio  
   ![Imported InDesign document opened in the GraFx Studio template designer, ready for automation](convert11.png){.screenshot}

## Preflight

**Preflight** is the essential first step in the conversion process  
During preflight, the engine checks your document for compatibility with GraFx Studio  
This ensures that the content you are converting can be adapted efficiently for automation and variations

### How preflight works

When you initiate a conversion, the preflight engine scans the document for features that may not be fully compatible with GraFx Studio  
If any incompatible elements are found, preflight offers three options:

1. **Save as PDF asset** – The element can be saved as a PDF asset and placed into the converted document, preserving its visual integrity  
2. **Ignore** – The preflight engine changes the missing feature to a supported version (e.g., stroke type in the example)  
3. **Fix the issue** – You can adjust the feature in Adobe® InDesign® and re-run the preflight

![Preflight result for Layer 1: TextFrame, with Ignore chosen instead of Convert to PDF, above Run again and Continue](convert19.png){.screenshot-full}

!!! info "Placed assets: pros and cons"

    **Benefits**  
    - **Preserves quality** – Original appearance is retained  
    - **Simplifies conversion** – Avoids the need for manual adjustments for complex elements  
    
    **Limitations**  
    - **Not editable** – Static elements cannot be edited within GraFx Studio  
      For example, if text is saved as a PDF asset, you cannot create a text variable to dynamically alter the text content

## Measurement units

The GraFx Studio document uses the measurement unit set on the rulers of your Adobe® InDesign® document. Pixels, millimeters, centimeters, inches and points are supported.

- When the horizontal and vertical rulers use different units, the horizontal unit is used
- When the horizontal unit is not one of the supported units, the vertical unit is used
- When neither is supported, the document uses millimeters

## Shape support

Shapes without an image inside are exported as shape frames, with their fill and stroke:

- **Built-in shapes** — rectangle, ellipse, triangle — arrive as the matching GraFx Studio shape
- **Custom shapes** — any other shape with a single path, such as a polygon or a shape drawn with the Pen tool — arrive as a shape frame with a custom path, which you can reshape with the [Pen tool](/GraFx-Studio/guides/shape-frame/#edit-a-path)

!!! warning "Known limitations in this version"
    - A shape made of more than one path, such as a compound path or a shape with a hole, is exported as PDF. Preflight flags these shapes
    - Lines are exported as PDF. Preflight shows the warning "Graphic line shapes are not supported"

## Drop Shadow support

Drop shadows applied at the **object level** in Adobe® InDesign® are supported and converted into GraFx Studio with defined constraints.

### Supported objects

- Shapes
- Image frames
- Text frames

### Supported parameters

- Opacity
- Distance
- Angle
- Size (mapped to **Blur** in GraFx Studio)
- Global Light
- X / Y offset

### Not supported

- Spread
- Blend mode
- Noise
- Shadows applied to Stroke, Fill, Text, or Graphic separately

### Preflight behavior

- A **warning is always shown** when a drop shadow is detected
- Unsupported parameters are ignored
- Visual appearance is preserved where possible

## Clipping mask support

A clipping mask is a shape that crops an image frame so only the part inside the shape shows through. The exporter translates InDesign® clipping setups into Studio-native clipping masks on image frames:

![Image with clipping mask and rounded corners](clip01.png){.screenshot-full}

!!! info "How the exporter detects a clipping mask"
    Clipping mask handling kicks in when a shape **contains an image**. Shapes without an image inside are exported as [shape frames](#shape-support). Place an image inside the shape in InDesign® if you want it converted to a clipping mask.

- **Built-in shapes** as clipping mask — rectangle, ellipse — with stroke and corner-radius properties preserved
- **Custom paths** as clipping mask — converted to a path-based clipping mask in Studio, with the path's stroke preserved
- **Nested shapes containing images** — when an image frame is pasted inside a shape, the **immediate parent shape** is exported as the clipping path, and the image's own clipping is applied on top. If that parent shape is itself nested inside further shapes, those additional parent frames are **ignored** and not exported.

A clipping mask made of more than one path is exported as PDF together with its image. Preflight flags these masks before export.

## Text background support

Adobe® InDesign® has no native text background, so designers often simulate one: a thick underline with a negative offset, which moves the underline up behind the glyphs so it covers them like a highlight.

The exporter recognizes this technique and converts it into a GraFx Studio [text background](/GraFx-Studio/guides/characterstyles/#background-color):

- Any underline with a **negative offset** and a **positive weight** is exported as a text background
- The technique is recognized whether it is set in a paragraph style, a character style, or directly on the text

Underlines without a negative offset are exported as regular underlines.

## Overprint support

[Overprint](/GraFx-Studio/concepts/overprint/) tells the press to print an element on top of the inks underneath, instead of knocking them out. The exporter carries over the **Overprint Fill** and **Overprint Stroke** settings from the Adobe® InDesign® Attributes panel:

- **Text frames** — overprint on fill and stroke
- **Shape frames** — overprint on fill and stroke

!!! warning "Overprint only takes effect on CMYK-based spot colors"
    In GraFx Studio, overprint only applies in a layout with the Print intent, and only when the fill or stroke uses a spot color whose secondary color is defined in CMYK. The setting is still exported for other colors, but the PDF output prints them as a normal knockout. See [When overprint applies](/GraFx-Studio/concepts/overprint/#when-overprint-applies).

## Compatibility

The plugin has been tested and is compatible with Adobe InDesign 2025, 2026.

## Supported features

The table below describes how Adobe® InDesign® features are converted, including where preflight intervention or fallback rendering is applied.

### Feature support table

Features marked with a green checkmark ✅ are fully supported.  
If a feature isn’t mentioned, it’s not supported.  
Some unsupported features are listed for clarity where it matters most.

| **Category**           | **Feature**                              | **Support Level** | **Notes**                                           |
|------------------------|------------------------------------------|-------------------|----------------------------------------------------|
| **Plugin UI**          | Selecting a folder for export            | ✅                |                                                    |
|                        | Selecting a page of the document to export | ✅              |                                                    |
|                        | Logging                                   | ✅                |                                                    |
|                        | Appearance color scheme                  | ✅                |                                                    |
| **Document**           | Page size                                | ✅                |                                                    |
|                        | Choose the page to import                | ✅                |                                                    |
|                        | All pages                                | ✅                | See [Export](#export-to-grafx-studio) for limitations |
|                        | Layouts                                  | ✅                | [Choose the layout](#alt-layouts) you want to export |
|                        | Bleeds                                   | ✅                | Exported from document settings                    |
|                        | Measurement units                        | ✅                | px, mm, cm, inch, pt — see [Measurement units](#measurement-units) |
| **Frames**             | Rotation                                 | ✅                | Includes text, image, ellipse, polygon             |
|                        | Blend modes                              | ⚠️                | Object-level only; stroke/fill/text may convert    |
|                        | Mirror / Shear                           | ⚠️                | Shear triggers preflight                           |
|                        | Z-index / stacking order                 | ✅                |                                                    |
|                        | Nested text frames                       | ✅                | Preflight warning shown — convert to PDF or ignore |
|                        | Nested frames in shapes                  | ✅                | Detected and included in preflight report          |
| **Text Frames**        | Font (name and style)                    | ✅                |                                                    |
|                        | Font size                                | ✅                |                                                    |
|                        | Tracking                                 | ✅                |                                                    |
|                        | Baseline shift                           | ✅                |                                                    |
|                        | Underline                                | ✅                |                                                    |
|                        | Text background                          | ✅                | Underline with negative offset and positive weight — see [Text background](#text-background-support) |
|                        | Strikethrough                            | ✅                |                                                    |
|                        | Superscript                              | ✅                |                                                    |
|                        | Subscript                                | ✅                |                                                    |
|                        | All caps                                 | ✅                |                                                    |
|                        | Text color                               | ✅                |                                                    |
|                        | Soft return, discretionary line break    | ✅                | Exported as expected                               |
|                        | Text columns                             | ✅                | Multi-column frames exported with column structure intact |
|                        | Bullet lists                             | ⚠️                | Exported; indentation may differ slightly          |
|                        | Numbered lists                           | ⚠️                | Exported; exact numbered markers may not be preserved |
| **Alignment**          | Left                                     | ✅                |                                                    |
|                        | Center                                   | ✅                |                                                    |
|                        | Right                                    | ✅                |                                                    |
|                        | Justified                                | ✅                | Includes the alignment of the last line            |
|                        | Top                                      | ✅                |                                                    |
|                        | Center (vertical)                        | ✅                |                                                    |
|                        | Bottom                                   | ✅                |                                                    |
| **Styles**             | Paragraph style                          | ✅                | Font must exist on platform                        |
|                        | Character style                          | ✅                | Font must exist on platform                        |
| **Image Frames**       | Arbitrary position                       | ✅                |                                                    |
|                        | Rotated content                          | ✅                |                                                    |
|                        | Stretched content                        | ✅                |                                                    |
|                        | Fill / Fit mappings                      | ✅                | Preflight converts fit modes accordingly           |
|                        | Horizontal / vertical flip               | ✅                |                                                    |
|                        | Shear                                    | ⚠️                | Preflight warning                                  |
|                        | High-resolution image support            | ✅                | Tested with 6000×6000 px                           |
|                        | Clipping mask — built-in shape           | ✅                | Rectangle, ellipse; stroke and corner radius preserved |
|                        | Clipping mask — custom path (single path) | ✅               | Path stroke preserved                              |
|                        | Clipping mask — more than one path       | ❌                | Exported as PDF together with its image; preflight warning |
|                        | Clipping mask — nested shape with image  | ✅                | Immediate parent shape used as clipping path; deeper parent frames are ignored |
| **Primitives**         | Rectangle, ellipse, triangle             | ✅                |                                                    |
|                        | Polygon                                  | ⚠️                | Stroke weight/size partially supported             |
|                        | Custom shapes (single path)              | ✅                | Editable shape frame with a custom path — see [Shape support](#shape-support) |
|                        | Shapes with more than one path           | ❌                | Exported as PDF; preflight warning                 |
|                        | Stroke weight                            | ✅                |                                                    |
|                        | Stroke color                             | ✅                | Predefined & custom                                |
|                        | Fill color                               | ✅                | Predefined & custom                                |
|                        | Overprint fill / stroke                  | ✅                | Text and shape frames — see [Overprint](#overprint-support) |
|                        | Corner radius                            | ✅                | Rectangle only                                     |
|                        | Triangle corner radius                   | ❌                |                                                    |
| **Colors**             | CMYK, RGB swatches                       | ✅                |                                                    |
|                        | Spot colors                              | ✅                |                                                    |
|                        | Custom RGB/CMYK                          | ✅                |                                                    |
|                        | LAB, HSB                                 | ⚠️                | Preflight: converts to CMYK or black               |
| **Preflight**          | Problem list                             | ✅                |                                                    |
|                        | Details view                             | ✅                |                                                    |
|                        | Centering object                         | ✅                | Clicking warning centers object                    |
|                        | No document open                         | ✅                | Does nothing                                       |
|                        | Switching documents resets preflight     | ✅                |                                                    |
|                        | Frame stroke issues                      | ✅                | Can be ignored or converted                        |
|                        | Tables not supported                     | ✅                | Converted to PDF                                   |
|                        | Text overflow                            | ✅                | Can be ignored or converted to image               |
|                        | Text variables converted                 | ✅                | Automatically mapped in Studio                     |
|                        | Unsupported gradients                    | ⚠️                | Radial gradients or unsupported color models trigger preflight |
| **Layers**             | Layer names                              | ✅                | Default names in Studio                            |
|                        | Hidden layers                            | ❌                | Not exported                                       |
|                        | Locked layers                            | ✅                | Exported as PDF                                    |
|                        | Hidden/locked objects                    | ✅                | Not exported                                       |
| **Pages**              | Export specific page                     | ✅                | Page dropdown updated in real time                 |
|                        | Export all pages                         | ✅                | Max 50 pages                                       |
|                        | Mixed page sizes                         | ✅                | Option to skip or unify sizes                      |
|                        | Page numbering in .zip name              | ✅                | Example: `3_Test.zip`                              |
|                        | Layout dropdown dynamic refresh          | ✅                |                                                    |
| **Visual Effects**     | Object opacity                           | ✅                | Applies to shapes, text, and image frames          |
|                        | Drop shadow (object-level)               | ✅                | See Drop Shadow details below                      |
|                        | Linear gradients                         | ✅                | Includes rotation and opacity                      |
|                        | Gradient opacity                         | ✅                | Combined with object opacity                       |
|                        | Blend modes (object)                     | ⚠️                | Object-level only; stroke, fill, or text convert   |
|                        | Image frame graphic opacity              | ✅                | Graphic opacity is respected                       |
|                        | Opacity with gradients                   | ✅                | Combined opacity preserved                         |
|                        | Opacity with drop shadow                 | ✅                | Effect opacity is respected                        |

### Legend

- ✅ **Supported** – Fully supported  
- ❌ **Unsupported** – Not supported in current version  

## Tips for successful conversion

### Simplify your design

Ensure your design uses basic text, shapes, and images for best results

### Check for unsupported features

Use the **Preflight** option in InDesign® to identify unsupported features before exporting

### Use linked assets

Make sure all images are properly linked and included in the export

### Have fonts installed in your environment

Font files are not included in the `.zip` and are not exported  
You should have all fonts installed in the platform  
Fonts will be applied to the template upon importing, and the match will be made by the font name  
Otherwise, the default font is used  

When you install the fonts after the import, GraFx Studio will try to apply them when you re-open the template

### Plan for automation

After importing to GraFx Studio, leverage smart template features to add business logic and automate variant creation

## Things to consider

- Colors not in RGB or CMYK color space (like HSB, LAB) are converted to CMYK or black  
- Adobe® Variables (like `<document_name>` `<current_date>`) are removed from text  
- Any item frame in Adobe® InDesign® (text/image) might have properties (background color, stroke, opacity)  
  Frame options are not detected by preflight and will be missed after export  
- Line shapes are always exported as `.pdf`, with a preflight warning  