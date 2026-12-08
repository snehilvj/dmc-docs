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



### FloatingWindowResizeHandle


Use `FloatingWindowResizeHandle` component to add a resize handle to the floating window.  

The `dimensions` prop on `FloatingWindow` controls the resize behavior:

* `initialWidth` / `initialHeight` – initial size of the window in px
* `minWidth` / `minHeight` – minimum size the window can be resized to
* `maxWidth` / `maxHeight` – maximum size the window can be resized to

The resize handle respects `constrainToViewport` and `constrainOffset` props.
It can be used with keyboard: arrow keys resize the window in 10px steps,
`Home` and `End` keys set the minimum and maximum size.




.. exec3::docs.floatingwindow.resize

### FloatingWindowResizeHandle defaults

By default, the handle displays a diagonal resize grip (⋰). Use `children` to provide a custom icon or other content.

The handle is positioned in the bottom-right corner of the window and has a default size of 20px by 20px. Its default style is:
```python
style= {
    "position": "absolute",
    "right": 0,
    "bottom": 0,
    "width": 20,
    "height": 20,
    "display": "flex",
    "alignItems": "center",
    "justifyContent": "center",
    "cursor": "nwse-resize"
}
```
You can override the default position and size using the corresponding props: `pos`, `right`, `bottom`, `w`, `h`, and `display`.

You can also override any default style or add additional styles using the `style` prop. For example:
```python
dmc.FloatingWindowResizeHandle(
    style={
        "width": 24,
        "height": 24,       
        "backgroundColor": "var(--mantine-color-gray-4)",
    }
)
```


### Current Position and Size

`currentPosition` is a read-only prop that reports the window's current position relative to the viewport as a dictionary 
with `x` (left) and `y` (top) coordinates, in pixels. It is updated after dragging or updating in a callback. Use it with 
Dash callbacks and persistence to track and restore the window's position.

`currentSize` is a read-only prop that reports the window's current size as a dictionary with `width` and `height` in
pixels. It is updated after resizing with `FloatingWindowResizeHandle` or the keyboard. Use it with Dash callbacks
and persistence to track and restore the window's size.

.. exec3::docs.floatingwindow.currentposition


### Lock axis

Use the axis prop to restrict window movement to a single axis. Set it to "x" to allow horizontal movement only, or "y" to allow vertical movement only.

.. exec3::docs.floatingwindow.lockaxis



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


#### FloatingWindowResizeHandle
.. style_props_text::

.. kwargs::FloatingWindowResizeHandle
