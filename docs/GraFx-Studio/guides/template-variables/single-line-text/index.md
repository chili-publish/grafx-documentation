# Single-line text Variables

## Create a Single-line text Variable

Under the Automate icon, click Variables, and add a variable with the "+" sign.

![Variable list holding one new variable, Firstname, next to its variable settings](slt00.png){.screenshot-full}

Choose "Single-line text" as the type.

Single-line text variables allow entering text in a single line.

## Set the Variable Name

Double-click the name, or choose "Rename" under the "..." menu.

![The name Firstname selected for editing in the variable list](slt01.png){.screenshot}

## Maximum Length

You can cap the number of characters a single-line text variable accepts. This is useful for keeping headlines, product names, or any layout-critical copy within bounds — both at design time and when end users fill in templates.

Set the limit in the variable's settings panel. When the limit is left empty, no cap is enforced.

![Maximum length setting in the variable settings](limit01.png){.screenshot}

The limit is enforced everywhere the variable can be edited:

- **Template Designer (Studio Workspace)** and **Studio UI** both show a counter on the input indicating how many characters remain.
- Once the limit is reached, no further input is accepted.
- Pasting text longer than the limit truncates the pasted text to fit.

![Headline input with 13 characters still allowed, its text trailing off in an ellipsis](counter1.png){.screenshot}

![The same Headline input in focus, with the counter down to 0 characters left](counter2.png){.screenshot}

The same limit is applied when the value comes in from a data source, ensuring consistent enforcement across manual and automated workflows.

## Set General Properties

![General properties of the variable: Required, Remove paragraph if empty, Prevent line break and Prefix/suffix](slt00.png){.screenshot-full}

- You can switch between single-line and multi-line text variable types at any time.
- When switching types, the value of the variable will be cleared.
- Prefix and suffix settings are also available for multi-line text variables.
- "Prevent line break" will prevent text wrap in the text frame.  
Text that doesn't fit shows a Text overflow error.

![Prevent line break setting](prevent_wrap.gif){.screenshot-full}

## User Interface

See [User Interface](../../template-variables/define/#user-interface) and [Visibility Conditions](../../template-variables/visibility/)