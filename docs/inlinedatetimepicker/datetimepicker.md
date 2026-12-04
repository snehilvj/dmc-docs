---
name: InlineDateTimePicker
description: Inline date and time picker with range support
endpoint: /components/inlinedatetimepicker
package: dash_mantine_components
category: Date Pickers
---

.. toc::
.. llms_copy::InlineDateTimePicker


### DatePicker props
`DateTimePicker` supports most of the `DatePicker` props, read through [DatePicker](/components/datepicker) documentation to learn about all component features that are not listed on this page.

### Simple Example


`InlineDateTimePicker` renders a calendar with a time picker inline, without a dropdown.
It combines [DatePicker](/components/datepicker) and [TimePicker](/components/timepicker)

.. exec::docs.inlinedatetimepicker.simple


### With Seconds
Set `withSeconds` prop to display seconds input in the time picker:

.. exec::docs.inlinedatetimepicker.seconds


### Range
Set `type="range"` to allow selecting a date and time range. In range mode, two time inputs are rendered for start and
end times, and a range summary is displayed below:


.. exec::docs.inlinedatetimepicker.range


### Value format

Use `valueFormat` prop to change [dayjs format](https://day.js.org/docs/en/display/format) of value label.

.. exec::docs.inlinedatetimepicker.valueformat

### n_submit prop

Use `n_submit` to trigger a callback when the user clicks the built-in checkmark button to confirm their date and time selection.

.. exec::docs.inlinedatetimepicker.n_submit

### debounce prop

Use `debounce` to specify the number of milliseconds to wait after the last change before triggering a callback.


.. exec::docs.inlinedatetimepicker.debounce


### Styles API

.. styles_api_text::

#### InlineDateTimePicker selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| calendarHeader | .mantine-InlineDateTimePicker-calendarHeader | Calendar header root element |
| calendarHeaderControl | .mantine-InlineDateTimePicker-calendarHeaderControl | Previous/next calendar header controls |
| calendarHeaderControlIcon | .mantine-InlineDateTimePicker-calendarHeaderControlIcon | Icon of previous/next calendar header controls |
| calendarHeaderLevel | .mantine-InlineDateTimePicker-calendarHeaderLevel | Level control (changes levels when clicked, month -> year -> decade) |
| levelsGroup | .mantine-InlineDateTimePicker-levelsGroup | Group of months levels |
| yearsList | .mantine-InlineDateTimePicker-yearsList | Years list table element |
| yearsListRow | .mantine-InlineDateTimePicker-yearsListRow | Years list row element |
| yearsListCell | .mantine-InlineDateTimePicker-yearsListCell | Years list cell element |
| yearsListControl | .mantine-InlineDateTimePicker-yearsListControl | Button used to pick months and years |
| monthsList | .mantine-InlineDateTimePicker-monthsList | Months list table element |
| monthsListRow | .mantine-InlineDateTimePicker-monthsListRow | Months list row element |
| monthsListCell | .mantine-InlineDateTimePicker-monthsListCell | Months list cell element |
| monthsListControl | .mantine-InlineDateTimePicker-monthsListControl | Button used to pick months and years |
| monthThead | .mantine-InlineDateTimePicker-monthThead | thead element of month table |
| monthRow | .mantine-InlineDateTimePicker-monthRow | tr element of month table |
| monthTbody | .mantine-InlineDateTimePicker-monthTbody | tbody element of month table |
| monthCell | .mantine-InlineDateTimePicker-monthCell | td element of month table |
| month | .mantine-InlineDateTimePicker-month | Month table element |
| weekdaysRow | .mantine-InlineDateTimePicker-weekdaysRow | Weekdays tr element |
| weekday | .mantine-InlineDateTimePicker-weekday | Weekday th element |
| day | .mantine-InlineDateTimePicker-day | Month day control |
| weekNumber | .mantine-InlineDateTimePicker-weekNumber | Week number td element |
| weekControl | .mantine-InlineDateTimePicker-weekControl | Week control button inside week number cell, rendered only in WeekPicker |
| datePickerRoot | .mantine-InlineDateTimePicker-datePickerRoot | Date picker root element, contains calendar and presets |
| presetsList | .mantine-InlineDateTimePicker-presetsList | Presets wrapper element |
| presetButton | .mantine-InlineDateTimePicker-presetButton | Preset button |
| root | .mantine-InlineDateTimePicker-root | Root element |
| timeWrapper | .mantine-InlineDateTimePicker-timeWrapper | Wrapper around time input and submit button |
| timeInput | .mantine-InlineDateTimePicker-timeInput | TimeInput |
| submitButton | .mantine-InlineDateTimePicker-submitButton | Submit button |
| rangeTimeWrapper | .mantine-InlineDateTimePicker-rangeTimeWrapper | Wrapper around two time inputs and submit button in range mode |
| rangeTimeInput | .mantine-InlineDateTimePicker-rangeTimeInput | Time input in range mode |
| rangeInfo | .mantine-InlineDateTimePicker-rangeInfo | Range dates preview in range mode |



### Keyword Arguments
.. style_props_text::

#### InlineDateTimePicker

.. kwargs::InlineDateTimePicker
