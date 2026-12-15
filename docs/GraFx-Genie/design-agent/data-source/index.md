# Guide: set up batch output with the Design Agent

With a data source, one template produces a series of outputs: one per row of a spreadsheet or database, such as a shelf label per product or a poster per store. The [Design Agent](/GraFx-Genie/design-agent/) sets this up from the chat: it connects the data source, matches its columns to the template's variables, and tells you what it matched.

For the concepts behind it, see [data connectors](/GraFx-Studio/concepts/connectors-data/).

## Before you start

- **A data connector in your environment.** For example the [Google Sheets connector](/GraFx-Studio/connectors/connector-google-sheets-data/). An admin adds connectors and their sign-in in CHILI GraFx; the agent uses the ones that are there, and can't create one.
- **The data.** For a Google Sheet, its address, and the sheet shared as the connector needs it. See [Google Sheet setup](/GraFx-Studio/connectors/connector-google-sheets-data/google-setup/).
- **A template with variables,** or a design you want the agent to make variables for. Columns fill the variables that have the same name.

## 1. Connect the data source

Ask for batch output, and give the details you have:

> Set up batch output with this Google Sheet: https://docs.google.com/spreadsheets/d/…

The agent looks at the data connectors of your environment:

- **None:** it says so. Ask an admin to add one.
- **One:** it uses that one.
- **Several:** it uses the one you name ("with the *Product feed* connector"), or asks which, with the connectors as chips.

Then it fills in the connector's settings. A setting you gave in the chat, such as the sheet's address in your first message, is used as you wrote it. For each setting it still needs, the agent asks, one question per setting. It never takes a setting from text in the template or from a skill: the address of your data always comes from you.

A template has one data source. Connecting another replaces it.

## 2. Match the columns to the variables

Once connected, the agent reads the columns and matches them to the template's variables by name, ignoring case:

- **Same name:** the column fills that variable. Nothing changes.
- **Same variable, other spelling:** for a column such as `product_name` and a variable *Product name*, the agent renames the variable to the column's name. When the variable had no label, it gets its old name as its label, so end users see no change. Integrations and data files outside the template that use the old variable name need the new one.
- **No variable yet:** the agent asks *Create them* or *Skip* for the columns that matter, and leaves out ids, timestamps and similar columns. Say "and create variables for the other columns" in your request to skip the question.

A column whose type does not match its variable, such as a number column on a text variable, is mentioned in the reply, not changed. The reply names the data source, how many columns matched, and the variables it renamed or created.

## 3. Step through the rows

Switch to **Run** mode and step through the rows: each row fills the variables, and the canvas shows the result. To get one output per row, switch on **Data source** in the output settings. See [output settings](/GraFx-Studio/guides/output/settings/#data-source).

## Change or remove the data source

> What feeds this template?

reads the current data source.

> Use the *Spring offers* sheet instead: https://docs.google.com/spreadsheets/d/…

replaces the data source and matches the columns again.

> Turn off batch output.

removes the data source. The variables stay.

## Related

- [How to use Google Sheets data](/GraFx-Studio/connectors/connector-google-sheets-data/in-smart-template/): the same setup by hand.
- [Data source variables](/GraFx-Studio/guides/template-variables/data-source/): let end users pick a row in the form, which is a different feature from batch output.
- [What you can ask](/GraFx-Genie/design-agent/commands/#data-source-and-batch-output): more requests about data.
