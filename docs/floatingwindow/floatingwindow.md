---
name: FloatingWindow
description: Draggable floating area
endpoint: /components/floatingwindow
package: dash_mantine_components
category: Overlay
---

.. toc::
.. llms_copy::FloatingWindow

### Usage

`FloatingWindow` creates a draggable element with a fixed position:

.. exec::docs.floatingwindow.usage



### Constrain to viewport

Use the `constrainToViewport` prop to restrict element movement to the viewport boundaries.
Without it, the element can be dragged outside the viewport:

.. exec3::docs.floatingwindow.constrain


### Constrain offset

Use the `constrainOffset` prop to set the offset from the viewport edges when constraining the element:

.. exec3::docs.floatingwindow.constrainoffset




### Drag handle selector

The `dragHandleSelector` prop allows specifying a selector of an element (or a group of elements) that should be used to drag the floating window.
If not specified, the entire root element is used as a drag target.

The `excludeDragHandleSelector` prop excludes elements within `dragHandleSelector` from the drag event.
In the following example, the close button is excluded from the drag event:

.. exec3::docs.floatingwindow.draghandleselector




### Enabled prop

Use the `enabled` option to enable or disable dragging:


.. exec3::docs.floatingwindow.enabled


### Set position

Use `initialPosition` to set the initial position when the window is rendered.

Use the `position` prop to change it in a callback. The window must be mounted and visible when position is
updated. The window must be mounted and visible when position is updated. This allows the component to measure its
dimensions and calculate its position correctly relative to the viewport.

The `initialPosition` and the `position` prop  accepts a dictionary with `top`, `left`, `right` and `bottom` properties,
from which you should only specify two (for example, `top` and `left`, `bottom` and `right`).

.. exec3::docs.floatingwindow.position

### Current Position

The `currentPosition` is a read-only prop that reports the window's current position in the viewport as a dictionary
with x (left) and y (top) coordinates, in pixels. It is updated after dragging or programmatic position changes.
Can be used with Dash callbacks and persistence to restore the window's position.

.. exec3::docs.floatingwindow.currentposition






### Styles API

.. styles_api_text::

#### FloatingWindow selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| root | .mantine-FloatingWindow-root | Root element |

#### FloatingWindow data attributes

| Selector | Attribute | Condition | Value |
|----------|-----------|-----------|-------|
| root | data-dragging | Window is being dragged | - |

### Keyword Arguments
.. style_props_text::

#### FloatingWindow

.. kwargs::FloatingWindow
