---
name: JsonViewer
description: Interactive JSON data viewer with expand/collapse, type indicators and copy to clipboard
endpoint: /components/json-viewer
package: dash_mantine_components
category: Data Display
---

.. toc::
.. llms_copy::JsonViewer


### Usage

`JsonViewer` is an interactive component for viewing JSON structures. It displays nested objects and arrays in an expandable tree.

Click a node to expand or collapse it and show or hide its contents.

.. exec::docs.jsonviewer.usage

### Default expand depth

Use the `defaultExpandDepth` prop to control how many levels are expanded by default. The root node is always expanded.
With `defaultExpandDepth=1` (the default), nested objects and arrays of the root node are collapsed:

.. exec::docs.jsonviewer.defaultexpanded

`defaultExpandDepth` is applied only when the component mounts. If the `value` is updated in a callback, the expansion
state is not reset automatically. You can either control the expanded nodes using `expandedPaths` (see the Expanded 
Paths section below) or return a new `JsonViewer` component from the callback to reset the expansion state.

The following example resets the component and reapply `defaultExpandDepth` when the data changes:

.. exec::docs.jsonviewer.defaultexpandedcallback

.. sourcetabs::docs/jsonviewer/data_update.py, docs/jsonviewer/defaultexpandedcallback.py
    :defaultExpanded: false
    :withExpandedButton: true

### Long arrays and objects

Use the `maxDisplayLength` prop (`100` by default) to limit the number of entries displayed for a single object or 
array. Remaining entries are replaced with a `"... N more items"` row.

Set `groupArraysAfterLength` to a number to split longer arrays into collapsible `[start...end]` groups instead.
`maxDisplayLength` does not apply to grouped arrays.

The following example uses a Plotly figure to demonstrate these props:

.. exec::docs.jsonviewer.longarrays

### Root name

Use `rootName` prop to display a label for the root node. Set it to `false` (default) to hide it:

.. exec::docs.jsonviewer.root


### Expand all / collapse all controls

Set `withControls` prop to display expand all and collapse all buttons. The controls are not displayed when `allExpanded` is set:

.. exec::docs.jsonviewer.controls

### All expanded
Set `allExpanded=True` to expand all nodes and disable collapse interactions:


.. exec::docs.jsonviewer.allexpanded

### Type badges and size

Set `withTypes` prop to display type badges next to values and `withSize` prop
to display the number of items in arrays and objects:

.. exec::docs.jsonviewer.types



### Copy button

Set `withCopy=True` prop to display a copy button when a row is hovered or focused:
Set `withCopyButton=True` to add a button to copy the entire JSON.

.. exec::docs.jsonviewer.copy


### Collapse long strings

Use `collapseStringsAfterLength` prop to truncate long strings. Truncated strings
display a "show more" button that reveals the full value.

String values longer than 20 characters wrap onto multiple lines. These values have `data-wrap` attribute, use it to change the wrapping behavior with [Styles API](https://mantine.dev/llms/styles-styles-api.md).

.. exec::docs.jsonviewer.collapse

### Custom labels

`sizeLabel` formats the total number of entries. `truncatedLabel` receives the number of hidden entries and returns the full row text.
Both functions receive a count and the node type (`'object'` or `'array'`).
`copyAllAriaLabel` sets the accessible name of the copy all button independently of its tooltip:

.. exec::docs.jsonviewer.labels


### Sort keys

Set `sortKeys` prop to sort object keys alphabetically. 

.. exec::docs.jsonviewer.sort

### Line numbers

Set `withLineNumbers=True` prop to display line numbers alongside the JSON content:

.. exec::docs.jsonviewer.linenumbers


### Chevrons

Set `withChevrons` prop to display expand/collapse chevrons next to collapsible nodes:

.. exec::docs.jsonviewer.chevrons


### Selected value
Use `selectedValue` and `selectedPath` to access the value selected by the user and its location in the JSON structure.
- `selectedValue`: The selected value.
- `selectedPath`: A list of keys or array indices identifying the selected value. An empty list represents the root.

.. exec::docs.jsonviewer.selected




### Expanded Paths

The `expandedPaths` prop identifies expanded nodes in the JSON tree. Each path is a list of strings representing
the route from the root to a node. Object keys represent object properties, and stringified indices represent array elements.

Mantine serializes each path into a single string, joining the segments with a null character (`\0`). In Python,
this character is represented as `\x00`.

For example, the path to the first contact's address would be:

```python
["user", "contacts", "0", "address"]
```

Its serialized form is:

```python
"user\x00contacts\x000\x00address"
```

.. exec::docs.jsonviewer.path

### Setting expandedPaths

When setting the `expandedPaths`, you can use a helper to create these paths:

```python
def serialize_path(segments):
    return "\0".join(str(segment) for segment in segments)
```

For example, to expand `user.address` and the first item in `user.contacts`:

```python
expanded_paths = [
    serialize_path(["user", "address"]),
    serialize_path(["user", "contacts", 0]),
]

dmc.JsonViewer(
    data=data,
    expandedPaths=expanded_paths,
)
```



###  Persistence

`JsonViewer` persists expanded nodes by default when `persistence=True`. The default `persisted_props` is ["expandedPaths"],
so users can refresh the page or return to the app and find the JSON tree in the same expanded state.

See the [Persistence](/persistence) docs for details on persistence settings and storage options.



### Highlight Items

Use `highlightItems` prop to highlight properties with diff-style colors. It is a dictionary: keys are property
paths, and values are `"added"` or `"removed"`:

As described in the Expanded Paths section above, Mantine expects the paths to be serialized as a single string with
segments separated by a null character `\0`

You can use a helper function:

```python
def serialize_path(segments):
    return "\0".join(str(segment) for segment in segments)

highlight_items = {
    serialize_path(["user", "name"]): "added",
    serialize_path(["user", "address", "city"]): "removed",
}
```


.. exec::docs.jsonviewer.highlight


## Keyboard navigation

`JsonViewer` supports keyboard navigation similar to the [Tree](/components/tree) component:

* `↑` / `↓` – move focus between visible nodes
* `→` – expand a collapsed node, or move focus to its first child
* `←` – collapse an expanded node, or move focus to its parent
* `Enter` / `Space` – toggle expand/collapse on collapsible nodes, trigger `onValueSelect` on primitive nodes
* `Ctrl + C` / `⌘ + C` – copy the focused node value when `withCopy` prop is set

## Accessibility

`JsonViewer` renders its content as an ARIA tree. `rootName` prop is used as the accessible name of the tree, when it is not set, the tree is labelled `JSON`.

The component is always rendered left-to-right, regardless of the [direction](/rtl) of the application.


### Styles API

.. styles_api_text::

#### JsonViewer Selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| root | .mantine-JsonViewer-root | Root element |
| node | .mantine-JsonViewer-node | Container for a single tree node |
| toggle | .mantine-JsonViewer-toggle | Expand/collapse chevron icon |
| key | .mantine-JsonViewer-key | Object key label |
| value | .mantine-JsonViewer-value | Primitive value display |
| bracket | .mantine-JsonViewer-bracket | Opening/closing brackets |
| type | .mantine-JsonViewer-type | Type badge |
| size | .mantine-JsonViewer-size | Item/key count label |
| ellipsis | .mantine-JsonViewer-ellipsis | Collapsed content indicator or show more/less button |
| copyButton | .mantine-JsonViewer-copyButton | Copy to clipboard button |
| content | .mantine-JsonViewer-content | Content wrapper with padding |
| row | .mantine-JsonViewer-row | Single row wrapper for a node |
| scrollarea | .mantine-JsonViewer-scrollarea | Scroll area wrapper |
| lineNumbers | .mantine-JsonViewer-lineNumbers | Line numbers column |
| wrapper | .mantine-JsonViewer-wrapper | Flex wrapper around line numbers and content |
| copyAllButton | .mantine-JsonViewer-copyAllButton | Copy all JSON button positioned at top-right corner |
| controls | .mantine-JsonViewer-controls | Expand all / collapse all controls container |
| control | .mantine-JsonViewer-control | Expand all / collapse all button |

#### JsonViewer CSS variables

| Selector | Variable | Description |
|----------|----------|-------------|
| root | --jv-radius | Border radius |
| root | --jv-fz | Font size |
| root | --jv-indent | Indent width per nesting level |

#### JsonViewer data attributes

| Selector | Attribute | Condition | Value |
|----------|-----------|-----------|-------|
| root | data-with-border | `withBorder` prop is set | - |
| node | data-type | - | `array`, `object` or primitive value type name |
| node | data-highlight | Node path is present in `highlightItems` | `added` or `removed` |
| row | data-root | Root node row | - |
| row | data-hoverable | Row can be expanded, collapsed or selected | - |
| toggle | data-expanded | Node is expanded | - |


### Keyword Arguments
.. style_props_text::

#### JsonViewer

.. kwargs::JsonViewer
