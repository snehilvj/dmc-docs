---
name: Tour
description: Guide users through your application with interactive step-by-step tours
endpoint: /components/tour
package: dash_mantine_components
category: Overlay
---

.. toc::
.. llms_copy::Tour

### Introduction

`Tour` is a step-by-step guide for application onboarding. It highlights target elements
one by one and displays a tooltip with navigation controls next to each of them.

.. exec::docs.tour.usage

### Tour steps

`steps` is a list of dictionaries describing the tour steps. Each dictionary supports the following properties:

| Prop | Description | Default |
|---|---|---|
| `target` | CSS selector of the element to highlight, e.g. `"#my-button"`. The selector is resolved when the step becomes active, so the element does not need to exist when the tour is rendered. | - |
| `title` | Step title. Can be a string or Dash component. | - |
| `body` | Step content. Can be a string or Dash component. | - |
| `position` | Tooltip position relative to the target element. Options include `"top"`, `"bottom"`, `"left"`, `"right"`, and their corresponding start/end variations. | `"bottom"` |
| `withOverlay` | Whether to display the overlay for this step. Overrides the Tour-level `withOverlay` setting. | - |
| `spotlightPadding` | Padding around the spotlight cutout, in pixels. Overrides the Tour-level `spotlightPadding` setting. | - |
| `spotlightRadius` | Border radius of the spotlight cutout, in pixels. Overrides the Tour-level `spotlightRadius` setting. | - |
| `withBeacon` | Whether to display a beacon for this step in beacon mode. Overrides the Tour-level `mode` behavior. | - |

The `target` property is optional. Steps without a target are displayed in the center of the screen.

`title` and `body` support Dash components, allowing you to include other components in a tour step.

You can update `steps` in a Dash callback. Make sure the tour is closed (`active=False`) before updating steps to
prevent it from displaying an outdated step.

### Complex example

A dashboard onboarding tour: it starts with a centered welcome step, scrolls to targets
inside `ScrollArea` and changes `position` and `spotlightPadding` of individual steps.


.. exec3::docs.tour.complex


### Beacon example

Set `mode="beacon"` to display pulsing beacons next to all targets instead of a sequential
walkthrough. Users can click beacons in any order to open tooltips. Beacons stay on the page
until `active` is set to `False`.

.. exec::docs.tour.beacon


### Interactive tutorial example

This example uses Dash components inside a Tour tooltip to create an  interactive guided tutorial. Clicking 
the button in the tooltip fills in the search field. The next step lets users try a search of their own.


.. exec3::docs.tour.interactive_tour

### Overlay configuration


* `withOverlay` – display the backdrop overlay, `True` by default
* `withOverlayInteraction` – allow users to interact with the highlighted element, `False` by default
* `closeOnOverlayClick` – close the tour when the overlay is clicked, `alse` by default

Dropdowns rendered in a portal (`Select`, `Menu`, etc.) are displayed below the tour.
To use them with `withOverlayInteraction`, set their `zIndex` to a value greater than
the tour `zIndex`, for example `comboboxProps={"zIndex": 10001}`.

.. exec::docs.tour.overlay
    :code: false

### Step targets

`target` prop of `steps` accepts a CSS selector. 

Steps without `target` are displayed in the center of the screen. Use them for welcome
and completion screens.

.. exec::docs.tour.target

### Tooltip position

Set `position` in `steps` to change the tooltip placement. If there is not enough
space, the tooltip flips to the opposite side. Use `position="center"` to place the tooltip over
the center of the target, for example, when the target is too large to fit the tooltip on any side.

.. exec::docs.tour.tooltip

### Custom labels

Use `labels` prop to translate navigation buttons:

.. exec::docs.tour.labels




### Keyboard navigation

Arrow keys are ignored while focus is inside the target element or an input.
Set `withKeyboardNavigation=False` to disable them.

### Accessibility

* The tooltip has `role="dialog"`, it is labeled by the step title and described by the step body
* Focus is moved to the tooltip when it opens and is returned to the previously focused element when the tour closes
* Focus is trapped inside the tooltip while the overlay is displayed
* Step counter changes are announced with `aria-live="polite"`
* Beacons are buttons labeled with `labels.beacon` and the step title, for example `Start tour: Settings`


### Styles API

.. styles_api_text::

#### Tour selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| root | .mantine-Tour-root | Root element |
| overlay | .mantine-Tour-overlay | Overlay that dims the page and contains the spotlight cutout |
| spotlight | .mantine-Tour-spotlight | Cutout in the overlay that highlights the current step target |
| tooltip | .mantine-Tour-tooltip | Floating element with the current step content |
| title | .mantine-Tour-title | Step title |
| body | .mantine-Tour-body | Step body content |
| navigation | .mantine-Tour-navigation | Container of the navigation buttons and step counter |
| navigationButton | .mantine-Tour-navigationButton | Previous and next step buttons |
| closeButton | .mantine-Tour-closeButton | Button that closes the tour |
| stepCounter | .mantine-Tour-stepCounter | Current step index displayed in the navigation |
| beacon | .mantine-Tour-beacon | Pulsing marker displayed on the step target before the tour starts |
| beaconPulse | .mantine-Tour-beaconPulse | Animated ring rendered inside the beacon |

#### Tour CSS variables

| Selector | Variable | Description |
|----------|----------|-------------|
| root | --tour-z-index | Controls `z-index` of all tour elements |
| root | --tour-overlay-color | Controls `fill` color of the overlay |
| root | --tour-tooltip-radius | Controls `border-radius` of the tooltip |
| root | --tour-tooltip-shadow | Controls `box-shadow` of the tooltip |
| root | --tour-beacon-size | Controls `width` and `height` of the beacon |
| root | --tour-beacon-color | Controls `background-color` of the beacon |
| root | --tour-color | Controls `background-color` of the beacon, set with `color` prop |

#### Tour data attributes

| Selector | Attribute | Condition | Value |
|----------|-----------|-----------|-------|
| overlay | data-with-overlay-interaction | `withOverlayInteraction` prop is set | - |
| tooltip | data-centered | Current step does not have a target element and is displayed in the center | - |


### Keyword Arguments
.. style_props_text::

#### Tour

.. kwargs::Tour
