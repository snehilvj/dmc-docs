---
name: Scroller
description: Horizontal scroll container with navigation controls
endpoint: /components/scroller
package: dash_mantine_components
category: Miscellaneous
---

.. toc::
.. llms_copy::Scroller

### Usage

`Scroller` is a horizontal scroll container that displays navigation controls (chevron buttons)
when content overflows its container. It supports native scrolling via trackpad, shift + mouse wheel,
or touch gestures.

.. exec::docs.scroller.usage
   
### Mouse drag scrolling

Set `draggable` prop to enable scrolling by clicking and dragging with the mouse.  The default is `True`.

.. exec::docs.scroller.draggable
   


### Scroll amount

Use the `scrollAmount` prop to control how many pixels the container scrolls when clicking
the navigation buttons. The default value is `200`.

.. exec::docs.scroller.scrollamount



### Custom icons

Use `startControlIcon` and `endControlIcon` props to replace default chevron icons
with custom icons:

.. exec::docs.scroller.icons



### Usage with Tabs

Use `Scroller` inside [Tabs](/components/tabs) to make the tabs list scrollable when there are too many tabs to fit in the available space:

.. exec::docs.scroller.tabs_example


### Styles API

.. styles_api_text::


#### Scroller selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| root | .mantine-Scroller-root | Root element |
| container | .mantine-Scroller-container | Scrollable container |
| content | .mantine-Scroller-content | Wraps component children |
| control | .mantine-Scroller-control | Start and end scroll control buttons |
| chevron | .mantine-Scroller-chevron | Chevron icon inside controls |

#### Scroller CSS variables

| Selector | Variable | Description |
|----------|----------|-------------|
| root | --scroller-control-size | Controls width and chevron size |
| root | --scroller-background-color | Background color for the control edge gradients |

#### Scroller data attributes

| Selector | Attribute | Condition | Value |
|----------|-----------|-----------|-------|
| container | data-draggable | `draggable` prop is set | - |
| control | data-position | - | "start" or "end" depending on control position |
| control | data-hidden | Control is hidden because scrolling is not available in that direction | - |



### Keyword Arguments
.. style_props_text::

#### Scroller

.. kwargs::Scroller
