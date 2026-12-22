# Create Output Settings

[What are output settings?](/GraFx-Studio/concepts/output-settings/)

<iframe width="690" height="388" src="https://www.youtube.com/embed/OmQYHIwrqwE?controls=1&mute=0&showinfo=0&rel=0&autoplay=0&loop=0" title="Create output settings in GraFx Studio" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

[Getting Started with GraFx Studio — full course](https://www.youtube.com/playlist?list=PLOzpLl2aXHcM)

## Create output settings

In GraFx Studio, go to **Manage > Output settings** to view and configure output settings.

By default, each output format has one preconfigured setting.

![Output settings list with one preconfigured setting per format, and the + Create button](os00.png){.screenshot-full}

To add a new setting, click the **+ Create** button.  
Give your setting a relevant name and choose an output file format.

![Create output setting dialog named Print Quality PDF, with the Output format list open on JPG, PNG, MP4, GIF and PDF](os03.png){.screenshot}

The new setting will appear in the list.

![The list with the new Print Quality PDF setting added below the default MP4, PDF and PNG rows](os04.png){.screenshot-full}

To delete a setting, use the **...** menu at the right end of the row.

![The row menu open, offering Edit output settings and Delete](os06.png){.screenshot}

If all settings are deleted, a placeholder will indicate no output settings exist.

![The empty state reading No output settings created, with a single Create button](os01.png){.screenshot-full}

---

Output settings vary depending on the file format.

## Generic Settings (all formats)

![Name, Description and Output format numbered 1 to 3, with the Download preview numbered 4](os14.png){.screenshot-full}

### Name and description

- **Name** (1) appears in the [Studio UI](/GraFx-Studio/guides/create-projects/#customize-your-project)
- **Description** (2) appears as a subtitle in the export UI

![A description typed as PDF settings for high quality print, repeated as the subtitle in the Download preview](os15.png){.screenshot-full}

### Output format

- Select the output format (3) — it can still be changed later.

### Watermark

- Enable this to apply a watermark to your output.
- Renders with watermark **do not** count as billable.
- Enter a non-empty watermark text.

---

## PDF Output Settings

See [Generic Settings](#generic-settings-all-formats)

![The whole PDF panel: Bar width reduction, Outline text, Output data source, Crop marks, Error handling, Watermark, PDF output conversion, Optional Content Groups, Color management, Image cropping, and Image resolution and compression](os12.png){.screenshot-full}

### Bar Width Reduction

Compensates for ink spread during printing (dot gain).  
Use positive values to make bars thinner, negative to make them wider.

### Outline Text

Outputs text as vector shapes instead of embedding fonts.  
This removes font dependencies in the resulting PDF.

![The Outline text switch, shown off, above the note that it removes font dependencies](os17.png){.screenshot}

### Data Source

When enabled, includes all records from the data source in the output.

![Output data source section of the PDF settings, with Use data source switched on, Max records per file set to 1 and the File name column field](pdf-data-source.png){.screenshot}

With **Use data source** on, two more settings appear:

| Setting | Effect |
|---|---|
| **Max records per file** | Splits the output over several PDFs, each with at most this number of records. Leave it empty for the default of 10,000. |
| **File name column** | Name of the data source column to name the files after. Each PDF gets the value of its record. Available when **Max records per file** is 1. |

A record without a usable value in that column gets the default file name. When a name occurs more than once, the next files get `(2)`, `(3)` and so on. Characters that aren't allowed in file names are removed.

In the API, these settings are `maxRecordsPerFile` and `dataSourceFileNameProperty`.

### Error Handling

Enable **Continue batch output after failure** to skip failed rows.  
A report is available in [Output Tasks](../tasks/).

![Error handling section of the PDF settings, with Continue batch output after failure switched on](errorhandling.png){.screenshot}

### Crop Marks

See [Crop Marks](/GraFx-Studio/concepts/crop-marks/).  
Define offset and weight (thickness).

![Crop marks switched on, with Offset set to 3 Millimeters and Weight to 0.25 Points](os16.png){.screenshot}

### PDF Output Conversion

![PDF Output version](os20.png){.screenshot}

In **Convert to version**, choose the required PDF version.

Example:
- PDF 1.4, 1.5, 1.6 or 1.7 (default)

Select the version required by your production partner.

PDF 1.4 can only be selected when [Output layers as optional content groups](#output-layers-as-optional-content-groups) is off.

### Output layers as optional content groups

Writes each included [layer](/GraFx-Studio/concepts/layers/) of the document as a named layer (optional content group) in the PDF, so layers can be switched on and off in a PDF viewer. On by default. With the switch off, the PDF is flat.

![The Optional Content Groups section, with Output layers as optional content groups switched on](optional-content-groups.png){.screenshot}

See [PDF layers](/GraFx-Studio/concepts/layers/#pdf-layers) for which layers are written, and whether they start switched on or off.

Layers need PDF 1.5 or later:

- While the switch is on, **PDF 1.4** can't be selected in **Convert to version**.
- With **PDF 1.4** selected, the switch is off and disabled, and the PDF is flat.

In the API and in settings files, this setting is `outputLayersAsOptionalContentGroups`. When it is not set, layers are written, except for PDF 1.4.

### Color Management

![Color management with Convert all CMYK colors to selected CMYK profile switched on, the Intended and Target CMYK profile lists, and the RGB switch disabled](os21.png){.screenshot}

Enable **Convert all CMYK colors to selected CMYK profile** to activate color transformation during export.

This applies to every CMYK color in the template, including the pixel data of placed CMYK images. Spot colors are not converted — they stay separate inks.

When enabled, you must define:

- **Intended CMYK profile** (required)  
- **Target CMYK profile** (required)

#### Intended CMYK profile (required when CMYK conversion is on)

Defines the original print condition the document is assumed to be prepared for.

This setting tells the system how existing CMYK values should be interpreted.

#### Target CMYK profile (required when CMYK conversion is on)

Defines the destination print condition to which colors are converted.

!!! warning
    If the intended and target profiles do not reflect the actual production workflow, visible color shifts may occur.

#### Convert all RGB colors to selected CMYK profile

Enable **Convert all RGB colors to selected CMYK profile** to also convert RGB content — such as photos and colors defined in RGB — to the target CMYK profile during export.

RGB conversion is a complementary step to CMYK conversion:

- The switch becomes available once both the **Intended CMYK profile** and **Target CMYK profile** are set. Until then, it is visible but disabled, with a tooltip explaining why.
- RGB colors with an embedded profile are converted using that embedded profile.
- For unmanaged RGB colors (no embedded profile), select the assumed source profile in the **Intended RGB profile** list that appears when the switch is on.

Available RGB profiles:

- Adobe RGB (1998)
- Apple RGB
- Color Match RGB
- HDTV (Rec. 709)
- PAL/SECAM
- SDTV NTSC
- SDTV PAL
- SMPTE-C
- sRGB IEC61966-2.1

#### What gets converted

| Content | Convert CMYK colors | Also converting RGB to CMYK |
|---------|---------------------|-----------------------------|
| CMYK colors in text and vector elements | Converted | Converted |
| Placed CMYK images | Converted | Converted |
| RGB colors in text and vector elements | Not converted | Converted |
| Placed RGB images | Not converted | Converted |
| Embedded RGB profiles | Kept | Replaced by the target profile |
| Spot colors | Kept as separate inks | Kept as separate inks |

Conversion changes color values only. Images keep their original pixel dimensions, and are not resampled.

Content inside a placed PDF is converted in the same way as content you place directly in a frame.

For a deeper explanation of color management concepts, see:

- [Color Management in CHILI GraFx](/GraFx-Studio/concepts/color-management/)

### Image Cropping

Turn on **Remove cropped-out image data** to remove the parts of images that fall outside the visible area of the PDF. The PDF gets smaller, and content you cropped out of an image, such as a person or a confidential detail, can't be extracted from the file.

![Remove cropped-out image data switched on, with Keep image data set to Inside the page and bleed](image-cropping.png){.screenshot}

**Keep image data** sets which part of each image stays in the PDF:

- **Inside the page and bleed** (default)
- **Inside the page**

Good to know:

- Off by default.
- Only image data is removed. Text and vector content outside the page stay as they are.
- Cropped images may be recompressed during export.
- Cropping adds processing time to each export.

### Image Resolution and Compression

Images are embedded at their original pixel dimensions by default. To make PDFs smaller, for example for on-screen use, choose an **Image quality**:

![The Image quality list open on Original, High quality, Small file size and Custom, each with a one-line description](image-quality.png){.screenshot}

| Image quality | Use | Color and grayscale images | Monochrome images |
|---|---|---|---|
| **Original** (default) | Keep images as they are. No extra processing time. | Unchanged | Unchanged |
| **High quality** | Print | Above 450 ppi: downsampled to 300 ppi, JPEG Maximum | Above 1800 ppi: downsampled to 1200 ppi, CCITT Group 4 |
| **Small file size** | Digital output | Color above 150 ppi: downsampled to 100 ppi; grayscale above 225 ppi: downsampled to 150 ppi; JPEG Low | Above 450 ppi: downsampled to 300 ppi, CCITT Group 4 |
| **Custom** | Your own values | See below | See below |

High quality and Small file size show their values in a read-only table. Downsampling uses bicubic interpolation.

How downsampling works:

- Resolution is measured per placement, from the size an image is drawn on the page.
- Only images above the threshold (**Above**) are downsampled, to the **Downsample to** resolution. Images below it keep their original resolution.
- Images are never upsampled.
- Only downsampled images are recompressed. The others stay as they are.
- Downsampling and compression add processing time to each export.

#### Custom

**Custom** has a group of settings for each image type: **Color images**, **Grayscale images** and **Monochrome images**. Custom starts from the values of the preset you had selected, or from High quality when you come from Original.

| Setting | Options |
|---|---|
| **Downsampling** | Bicubic, Average, Subsampling or Off. Off keeps the resolution, hides Downsample to and Above, and applies the chosen compression to every image of that type. |
| **Downsample to** | Target resolution in ppi, a whole number. |
| **Above** | Threshold in ppi, a whole number, equal to or higher than Downsample to. |
| **Compression** | Color and grayscale: JPEG, ZIP or Retain existing. Monochrome: CCITT Group 4, ZIP or Retain existing. |
| **Quality** | JPEG only: Minimum, Low, Medium, High or Maximum. |

When you reopen an output setting, values that match a preset open as that preset. Any other combination opens as Custom.

---

## HTML Output Settings

See [Generic Settings](#generic-settings-all-formats)

![HTML output settings, the format tagged Experimental, with no scaling or quality controls](os-18.png){.screenshot-full}

### Data Source

When enabled, includes all records from the data source in the output.

![Data source section of the HTML settings, with Use data source switched on](output.png){.screenshot}

### Error Handling

Enable **Continue batch output after failure** to skip failed rows.  
A report is available in [Output Tasks](../tasks/).

![Error handling section of the HTML settings, with Continue batch output after failure switched on](errorhandling.png){.screenshot}

---

## JPG Output Settings

![JPG output settings, with Scaling on 1x and Quality on 90%](os13.png){.screenshot-full}

### Scaling

Adjusts output resolution.  
Higher resolution assets (if available) are used automatically.

### Quality

Set compression quality (1% to 100%).  
Higher values mean larger file size but better image fidelity.

### Data Source

Exports all data source records as individual JPG files in a ZIP.

![Data source section of the JPG settings, with Use data source switched on](output.png){.screenshot}

### Error Handling

Enable **Continue batch output after failure** to skip failed rows.  
A report is available in [Output Tasks](../tasks/).

![Error handling section of the JPG settings, with Continue batch output after failure switched on](errorhandling.png){.screenshot}

---

## PNG Output Settings

![PNG output settings, with a Scaling dropdown on 1x and no quality slider](os09.png){.screenshot-full}

### Scaling

Same behavior as in JPG output.

### Data Source

Exports all records as individual PNG files in a ZIP.

![Data source section of the PNG settings, with Use data source switched on](output.png){.screenshot}

### Error Handling

Enable **Continue batch output after failure** to skip failed rows.  
A report is available in [Output Tasks](../tasks/).

![Error handling section of the PNG settings, with Continue batch output after failure switched on](errorhandling.png){.screenshot}

---

## GIF Output Settings

![GIF output settings, with Scaling on 1x and Frame rate on 5 fps](os11.png){.screenshot-full}

### Scaling

Same behavior as in JPG and PNG output.

### Frame Rate

Set the number of animation frames per second.

### Data Source

Exports all records as individual GIFs in a ZIP.

![Data source section of the GIF settings, with Use data source switched on](output.png){.screenshot}

### Error Handling

Enable **Continue batch output after failure** to skip failed rows.  
A report is available in [Output Tasks](../tasks/).

![Error handling section of the GIF settings, with Continue batch output after failure switched on](errorhandling.png){.screenshot}

---

## MP4 Output Settings

![MP4 output settings, with Scaling on 1x and Frame rate on 30 fps](os10.png){.screenshot-full}

### Scaling

Same as other image/video formats.

### Frame Rate

Set the number of animation frames per second.

### Data Source

Exports all records as MP4s in a ZIP.

![Data source section of the MP4 settings, with Use data source switched on](output.png){.screenshot}

### Error Handling

Enable **Continue batch output after failure** to skip failed rows.  
A report is available in [Output Tasks](../tasks/).

![Error handling section of the MP4 settings, with Continue batch output after failure switched on](errorhandling.png){.screenshot}