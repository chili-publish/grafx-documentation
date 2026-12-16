# Guide: copy from another template or component

Reuse what you built in another template or library component. Say what to copy, and the [Design Agent](/GraFx-Genie/design-agent/) brings it across with what it needs to work.

## Look first

Ask what the other template holds:

> What's in template *Summer leaflet*?

> Which variables does the *Promo slot* component have?

When several templates in your environment match the name, the agent asks which, with up to four chips.

"This template" is always the open one. A template you name is always another one, even when the names look alike.

## Copy what you need

> Copy the *Price* variable and its action from *Summer leaflet*.

> Copy the layouts from template *Default formats*.

> Copy the frames of the *A4 portrait* layout of *Summer leaflet* onto this layout.

> Copy the animations from the *Story* layout of *Summer leaflet* to the *Story* layout.

Copy **variables, layouts, frames and Actions** by name or all of a kind, and **animations** per layout. What you name brings what it needs:

- **An Action**: the frames and variables it uses.
- **A text frame**: the variables in its text.
- **A group's name**: its variables.

| What | How it comes across |
|---|---|
| Frames | Onto the layout you name, else the selected one. Scaled to fit and centered, with font sizes, strokes and corners. |
| Images in frames | Keep their asset when this template uses the same media connector. Otherwise the frame is empty. |
| Image variables | Their connector, else your environment's default media connector. |
| Animations | Every frame animation on the layout you name. Each goes onto the frame with the same name in this template, or a frame copied in the same request. A frame without a match gets none. |
| Actions | Work in Run mode, like any Action. The chat lists them under the reply. |
| Into a component | The agent leaves out what a component can't hold. |

## When a name already exists

For each variable, layout, frame or Action name this template already has, the agent asks:

- **Use existing**: the copy uses what this template has.
- **Copy as new**: the copy comes across as *Name 2*. Copied Actions use the new name.

## Check the result

The reply lists what came across, what was renamed or scaled, and what didn't, and why. It does not list a frame whose animation found no match, so play the animation to check. To remove the copy, undo it with ++ctrl+z++ (++cmd+z++ on macOS).

!!! warning "One source per request"
    The agent opens one other template or component per request. To copy from two, ask for the first, then the second.

## Related

- [What you can ask](/GraFx-Genie/design-agent/commands/#copy-from-another-template): more requests.
- [Components](/GraFx-Studio/concepts/components/): building blocks that stay linked, instead of a one-time copy.
