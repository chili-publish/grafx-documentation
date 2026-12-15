# Guide: copy from another template or component

The variables, layouts, frames, animations and Actions you built once can come across to another template. Name the template or the component of your environment's library, say what to copy, and the [Design Agent](/GraFx-Genie/design-agent/) copies it, with what it needs to work.

## Look first

Ask what the other template holds before you copy:

> What's in template *Summer leaflet*?

> Which variables does the *Promo slot* component have?

The agent finds the template by name in your environment. When several match, it asks which, with up to four as chips. "This template" is always the open one; a template you name is another one, even when the names look alike.

## Copy what you need

> Copy the *Price* variable and its action from *Summer leaflet*.

> Copy the layouts from template *Master formats*.

> Copy the frames of the *A4 portrait* layout of *Summer leaflet* onto this layout.

> Copy the fade animation from the *Story* layout of *Summer leaflet* to the *Story* layout.

You can copy variables, layouts, frames, animations and Actions, by name or all of a kind. What you name comes with what it needs: an Action brings the frames and variables it uses, a text frame the variables in its text, and a group's name brings its variables.

How each kind comes across:

| What | How it comes across |
|---|---|
| Frames | Onto the layout you name, else the selected one. They are scaled to fit the layout and centered, with font sizes, strokes and corners scaled along. |
| Images in frames | An image keeps its asset when this template uses the same media connector of your environment. Otherwise the frame comes across empty. |
| Image variables | Their connector, else your environment's default media connector. |
| Actions | They work in Run mode, like any Action. The chat lists them under the reply. |
| Into a component | What a component can't hold is left out. |

## When a name already exists

When this template already has a variable, layout, frame or Action with the same name, the agent asks, one question per name:

- **Use existing:** the copy uses what this template has.
- **Copy as new:** the copy comes across as *Name 2*, and the copied Actions use the new name.

## Check the result

The reply says what came across, what was renamed or scaled, and what didn't, with the reason. The whole copy is one undo step: ++ctrl+z++ (++cmd+z++ on macOS) removes it.

The agent opens one other template or component per request. To copy from two, ask for the first, then for the second.

## Related

- [What you can ask](/GraFx-Genie/design-agent/commands/#copy-from-another-template): more requests.
- [Components](/GraFx-Studio/concepts/components/): reusable building blocks that stay linked, instead of a one-time copy.
