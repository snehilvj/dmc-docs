---
name: OverflowList
description: Hide items that do not fit in a container and display them as a single collapsed item
endpoint: /components/overflowlist
package: dash_mantine_components
category: Data Display
---

.. toc::
.. llms_copy::OverflowList

### Simple Example

The `OverflowList` hides items that do not fit in a container.  In this example. `data` is a list of strings. By default,
the overflow indicator displays +N, where N is the number of items that do not fit.

.. exec::docs.overflowlist.simple

### Usage with custom components
Use `renderItem` to customize how each item is displayed and `renderOverflow` to customize the overflow indicator.

This example renders each string as a `Badge` and uses a custom overflow indicator that displays the number of hidden
items followed by "more".

.. functions_as_props::

.. exec::docs.overflowlist.usage
    :code: false

.. sourcetabs::docs/overflowlist/usage.py, assets/examples-js/overflowlist.js
    :defaultExpanded: true
    :withExpandedButton: true 

### Data type
The data prop supports a list of any data type. This example uses a list of dictionaries instead of strings for each item.
Each dictionary has a value and label property. The `renderItem` function uses these properties to render the same badges
as in the previous example.

.. sourcetabs::docs/overflowlist/usage2.py, assets/examples-js/overflowlist2.js
    :defaultExpanded: true
    :withExpandedButton: true 

### Max rows
Use `maxRows` to limit visible rows count. By default, 1 row is visible.
Refer to the first example to see the JavaScript function definitions


.. exec::docs.overflowlist.maxrows

### Max visible items
Use `maxVisibleItems` to limit visible items count. By default, there is no limit.

.. exec::docs.overflowlist.maxvisible

### Collapse from
By default, items are collapsed from the end. Set `collapseFrom="start"` to collapse items from the beginning, for 
example to keep the last items of breadcrumbs visible.


.. exec::docs.overflowlist.collapsefrom

### Hovercard example

You can use any React components in `renderOverflow` function. This example displays collapsed items inside `HoverCard`.

Note that this uses the Mantine `HoverCard` component directly, rather than the DMC version of the HoverCard.  More details
in the [Functions as props](/functions-as-props) section.

.. exec::docs.overflowlist.hovercard


### Styles API

.. styles_api_text::

#### OverflowList selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| root | .mantine-OverflowList-root | Root element |

#### OverflowList CSS variables

| Selector | Variable | Description |
|----------|----------|-------------|
| root | --ol-gap | Controls gap between items |


### Keyword Arguments
.. style_props_text::

#### OverflowList

.. kwargs::OverflowList
