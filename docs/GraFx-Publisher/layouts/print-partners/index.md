# Layouts print partners

Link an [export profile](/GraFx-Publisher/layouts/exports/#export-settings) to a **print partner**, and users can order a document from that printer straight from the portal. Combine user groups and print partners in the export settings so each user only sees the printer that is relevant to them.

An order creates:

- A production-ready PDF that matches the print partner's specifications
- An order XML with all the order details, for the print partner's systems

Both files go to the print partner's FTP server. The printer handles payment and delivery.

## Create a print partner

1. Open **Admin Console** > **Extensions** > **Installed** > **Layouts** > **Print partners**.
2. Click **New print partner**.
3. Enter a **name** and continue.

Then set up the FTP server, the order form, and the job XML.

## FTP server settings

The PDFs and job XML files reach the printer over FTP. Your print partner gives you the connection details. In **File path**, enter the folder on the printer's FTP server where the files go.

## Order form

The **job description variables** build the order form users fill in when they order. Click **Add new** to add an item, and drag the handles to reorder the list.

| Item | Purpose |
|---|---|
| **Title** | A section heading |
| **Help text** | Explanatory text |
| **Divider** | A visual break between sections |
| **Text** | A single-line text field |
| **Textarea** | A multi-line text field |
| **Integer** | A number |
| **Email** | An email address |
| **Dropdown** | Fixed options, for example quantities or finishes |
| **Checkbox** | An optional extra |
| **Date** | A date picker |

Turn on **User entry** for fields users fill in, and **Required field** where a value is mandatory. Users can't continue until every required field is filled in.

## Job XML template

The job XML brings the order data into the print partner's automated systems. Its structure depends on what the printer needs, so your template partner or print partner usually helps set it up.

The template uses [Twig](https://twig.symfony.com/). It can include the job description variables and the variables of the GraFx Publisher document. Agree on the XML structure with your print partner before you go live.

Once the print partner is set up, link it to an export profile in the [export settings](/GraFx-Publisher/layouts/exports/#export-settings), then assign that profile to the [template](/GraFx-Publisher/layouts/templates/#export-options).
