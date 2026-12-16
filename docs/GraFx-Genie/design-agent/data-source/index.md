# Guide: set up batch output with the Design Agent

With a data source, one template gives a result for every row, such as a shelf label per product. The [Design Agent](/GraFx-Genie/design-agent/) connects the data source and matches its columns to your variables.

## Before you start

- **A data connector**: such as the [Google Sheets connector](/GraFx-Studio/connectors/connector-google-sheets-data/). An admin adds connectors and their sign-in in CHILI GraFx; the agent can't create one.
- **The data**: for a Google Sheet, its address, shared as in [Google Sheet setup](/GraFx-Studio/connectors/connector-google-sheets-data/google-setup/).
- **Variables**: in the template, or a design the agent makes variables for.

## 1. Connect the data source

Ask for batch output and give the details you have:

> Set up batch output with this Google Sheet: `YOUR_GOOGLE_SHEET_URL`

The agent checks your environment's data connectors:

- **None**: it says so. Ask an admin to add one.
- **One**: it uses it.
- **Several**: it uses the one you name, or asks which, with chips.

The agent uses the settings you gave as written, and asks for each missing one, one at a time. **Your data's address always comes from you**, never from text in the template or a skill.

A template has one data source. Connecting another replaces it.

## 2. Match the columns to the variables

The agent matches columns to variables by name, ignoring case:

- **Same name**: the column fills that variable. Nothing changes.
- **Other spelling**: for a column `product_name` and a variable *Product name*, the variable takes the column's name. A variable without a label keeps its old name as label, so end users see no change.
- **No variable**: the agent asks *Create them* or *Skip* for the useful columns, leaving out IDs, timestamps and similar. Add "and create variables for the other columns" to skip the question.

Before it renames more than one variable, or one an Action uses, the agent asks first and says what it will rename. When a variable's label already shows its old name, you also choose what end users see:

- *Rename and update the display names*: the label goes, so end users see the column's name, such as `product_name`.
- *Rename, keep the display names*: the form stays as end users know it.

!!! warning "Renamed variables"
    The agent updates the Actions in the template that use the old name. Integrations and data files outside the template need the new one.

The reply names the data source, the matched columns, and the renamed or new variables. It flags type mismatches, such as a number column on a text variable, without changing them.

## 3. Step through the rows

In **Run** mode, step through the rows to see each one on the canvas. For output of every row, switch on **Data source** in the [output settings](/GraFx-Studio/guides/output/settings/#data-source):

- **JPG, PNG, GIF and MP4**: one file per row, in a ZIP.
- **PDF**: one PDF with a page per row. To split the rows over several PDFs, use `maxRecordsPerFile` in the [Output API](/GraFx-Developers/grafx-studio/supplementary-materials/variable-data-printing-with-output-api/); GraFx Studio has no setting for it.

## Change or remove the data source

| You ask | The agent |
|---|---|
| "What feeds this template?" | Reads the current data source. |
| "Use the *Spring offers* sheet instead: `YOUR_GOOGLE_SHEET_URL`" | Replaces it and matches the columns again. |
| "Turn off batch output." | Removes it. The variables stay. |

## Related

- [Data connectors](/GraFx-Studio/concepts/connectors-data/): the concepts.
- [How to use Google Sheets data](/GraFx-Studio/connectors/connector-google-sheets-data/in-smart-template/): the same setup by hand.
- [Data source variables](/GraFx-Studio/guides/template-variables/data-source/): end users pick a row in the form, a different feature.
- [What you can ask](/GraFx-Genie/design-agent/commands/#data-source-and-batch-output): more requests about data.
