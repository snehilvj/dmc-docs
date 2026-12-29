---
name: ResourcesSchedule
description: Displays events in a calendar organized by resources such as rooms, employees, or equipment. Supports day, week, and month views.
endpoint: /components/resources-schedule
package: dash_mantine_components
category: Miscellaneous
---

.. toc::
.. llms_copy::ResourcesSchedule


### Usage

`ResourcesSchedule` is a wrapper component that combines `ResourcesDayView`, `ResourcesWeekView`, and `ResourcesMonthView`
into a single component with view switching. It manages the current view and date state, passing
common props to all three views automatically.

Use `ResourcesSchedule` for events organized  by resources such as rooms, employees, or equipment

.. exec::docs.resourcesschedule.usage


.. sourcetabs::docs/resourcesschedule/data.py, docs/resourcesschedule/usage.py
    :defaultExpanded: true
    :withExpandedButton: true

###  Date and View

Use the `date` and `view` prop to set the initial date and view, or update it in a callback.

This example starts the resource schedule in the week view by setting view="week".

.. exec::docs.resourcesschedule.date_view

### Event click data
Use the `eventClickData` prop to access the event data when a user clicks an event in the calendar. 

This example displays the complete event data in a modal.


.. exec::docs.resourcesschedule.eventclickdata


### View-specific props

Use `dayViewProps`, `weekViewProps`, and `monthViewProps`  to pass props
to the corresponding view component, for example to set different time ranges for Day and Week views.

For more information on the props available, see the Mantine docs for each view component:

* [ResourcesDayView](https://mantine.dev/schedule/resources-day-view/) - Single day with time slots
* [ResourcesWeekView](https://mantine.dev/schedule/resources-week-view/) - Full week with time slots
* [ResourcesMonthView](https://mantine.dev/schedule/resources-day-view/) - Calendar month grid

### More information

For additional details on customizing labels, localization, and event data, see the [Schedule](/components/schedule) documentation and the
upstream Mantine documentation.


### Styles API

.. styles_api_text::


#### ResourcesSchedule selectors

| Selector | Static selector | Description |
|----------|----------------|-------------|
| root | .mantine-ResourcesSchedule-root | Root element |
| resourcesDayView | .mantine-ResourcesSchedule-resourcesDayView | ResourcesDayView root element |
| resourcesDayViewRoot | .mantine-ResourcesSchedule-resourcesDayViewRoot | ResourcesDayView root container |
| resourcesDayViewInner | .mantine-ResourcesSchedule-resourcesDayViewInner | ResourcesDayView inner container |
| resourcesDayViewTimeLabelsRow | .mantine-ResourcesSchedule-resourcesDayViewTimeLabelsRow | ResourcesDayView time labels row |
| resourcesDayViewScrollArea | .mantine-ResourcesSchedule-resourcesDayViewScrollArea | ResourcesDayView scroll area |
| resourcesDayViewCorner | .mantine-ResourcesSchedule-resourcesDayViewCorner | ResourcesDayView top-left corner |
| resourcesDayViewTimeLabel | .mantine-ResourcesSchedule-resourcesDayViewTimeLabel | ResourcesDayView time label |
| resourcesDayViewResourceLabel | .mantine-ResourcesSchedule-resourcesDayViewResourceLabel | ResourcesDayView resource label |
| resourcesDayViewRow | .mantine-ResourcesSchedule-resourcesDayViewRow | ResourcesDayView resource row |
| resourcesDayViewRowSlot | .mantine-ResourcesSchedule-resourcesDayViewRowSlot | ResourcesDayView time slot |
| resourcesDayViewRowSlots | .mantine-ResourcesSchedule-resourcesDayViewRowSlots | ResourcesDayView slots container |
| resourcesDayViewBackgroundEvent | .mantine-ResourcesSchedule-resourcesDayViewBackgroundEvent | ResourcesDayView background event |
| resourcesDayViewAllDayEvent | .mantine-ResourcesSchedule-resourcesDayViewAllDayEvent | ResourcesDayView all-day event |
| resourcesDayViewCurrentTimeIndicator | .mantine-ResourcesSchedule-resourcesDayViewCurrentTimeIndicator | ResourcesDayView current time indicator container |
| resourcesDayViewCurrentTimeIndicatorLine | .mantine-ResourcesSchedule-resourcesDayViewCurrentTimeIndicatorLine | ResourcesDayView current time indicator line |
| resourcesDayViewCurrentTimeIndicatorThumb | .mantine-ResourcesSchedule-resourcesDayViewCurrentTimeIndicatorThumb | ResourcesDayView current time indicator thumb |
| resourcesDayViewEventWrapper | .mantine-ResourcesSchedule-resourcesDayViewEventWrapper | ResourcesDayView event wrapper |
| resourcesDayViewDragPreview | .mantine-ResourcesSchedule-resourcesDayViewDragPreview | ResourcesDayView drag preview ghost element |
| resourcesDayViewResizeHandle | .mantine-ResourcesSchedule-resourcesDayViewResizeHandle | ResourcesDayView event resize handle |
| resourcesDayViewGroupColumn | .mantine-ResourcesSchedule-resourcesDayViewGroupColumn | ResourcesDayView group label column |
| resourcesDayViewGroupColumnEmpty | .mantine-ResourcesSchedule-resourcesDayViewGroupColumnEmpty | ResourcesDayView empty group column cell |
| resourcesWeekView | .mantine-ResourcesSchedule-resourcesWeekView | ResourcesWeekView root element |
| resourcesWeekViewRoot | .mantine-ResourcesSchedule-resourcesWeekViewRoot | ResourcesWeekView root container |
| resourcesWeekViewInner | .mantine-ResourcesSchedule-resourcesWeekViewInner | ResourcesWeekView inner container |
| resourcesWeekViewHeaderRows | .mantine-ResourcesSchedule-resourcesWeekViewHeaderRows | ResourcesWeekView header rows container |
| resourcesWeekViewHeaderContent | .mantine-ResourcesSchedule-resourcesWeekViewHeaderContent | ResourcesWeekView header content container |
| resourcesWeekViewDayLabelsRow | .mantine-ResourcesSchedule-resourcesWeekViewDayLabelsRow | ResourcesWeekView day labels row |
| resourcesWeekViewDayLabel | .mantine-ResourcesSchedule-resourcesWeekViewDayLabel | ResourcesWeekView day label |
| resourcesWeekViewDayLabelWeekday | .mantine-ResourcesSchedule-resourcesWeekViewDayLabelWeekday | ResourcesWeekView day label text in days layout |
| resourcesWeekViewCell | .mantine-ResourcesSchedule-resourcesWeekViewCell | ResourcesWeekView day cell in days layout |
| resourcesWeekViewTimeLabelsRow | .mantine-ResourcesSchedule-resourcesWeekViewTimeLabelsRow | ResourcesWeekView time labels row |
| resourcesWeekViewScrollArea | .mantine-ResourcesSchedule-resourcesWeekViewScrollArea | ResourcesWeekView scroll area |
| resourcesWeekViewCorner | .mantine-ResourcesSchedule-resourcesWeekViewCorner | ResourcesWeekView top-left corner |
| resourcesWeekViewTimeLabel | .mantine-ResourcesSchedule-resourcesWeekViewTimeLabel | ResourcesWeekView time label |
| resourcesWeekViewResourceLabel | .mantine-ResourcesSchedule-resourcesWeekViewResourceLabel | ResourcesWeekView resource label |
| resourcesWeekViewRow | .mantine-ResourcesSchedule-resourcesWeekViewRow | ResourcesWeekView resource row |
| resourcesWeekViewRowSlot | .mantine-ResourcesSchedule-resourcesWeekViewRowSlot | ResourcesWeekView time slot |
| resourcesWeekViewRowSlots | .mantine-ResourcesSchedule-resourcesWeekViewRowSlots | ResourcesWeekView slots container |
| resourcesWeekViewBackgroundEvent | .mantine-ResourcesSchedule-resourcesWeekViewBackgroundEvent | ResourcesWeekView background event |
| resourcesWeekViewAllDayEvent | .mantine-ResourcesSchedule-resourcesWeekViewAllDayEvent | ResourcesWeekView all-day event |
| resourcesWeekViewCurrentTimeIndicator | .mantine-ResourcesSchedule-resourcesWeekViewCurrentTimeIndicator | ResourcesWeekView current time indicator container |
| resourcesWeekViewCurrentTimeIndicatorLine | .mantine-ResourcesSchedule-resourcesWeekViewCurrentTimeIndicatorLine | ResourcesWeekView current time indicator line |
| resourcesWeekViewCurrentTimeIndicatorThumb | .mantine-ResourcesSchedule-resourcesWeekViewCurrentTimeIndicatorThumb | ResourcesWeekView current time indicator thumb |
| resourcesWeekViewEventWrapper | .mantine-ResourcesSchedule-resourcesWeekViewEventWrapper | ResourcesWeekView event wrapper |
| resourcesWeekViewDragPreview | .mantine-ResourcesSchedule-resourcesWeekViewDragPreview | ResourcesWeekView drag preview ghost element |
| resourcesWeekViewResizeHandle | .mantine-ResourcesSchedule-resourcesWeekViewResizeHandle | ResourcesWeekView event resize handle |
| resourcesWeekViewGroupColumn | .mantine-ResourcesSchedule-resourcesWeekViewGroupColumn | ResourcesWeekView group label column |
| resourcesWeekViewGroupColumnEmpty | .mantine-ResourcesSchedule-resourcesWeekViewGroupColumnEmpty | ResourcesWeekView empty group column cell |
| resourcesMonthView | .mantine-ResourcesSchedule-resourcesMonthView | ResourcesMonthView root element |
| resourcesMonthViewRoot | .mantine-ResourcesSchedule-resourcesMonthViewRoot | ResourcesMonthView root container |
| resourcesMonthViewScrollArea | .mantine-ResourcesSchedule-resourcesMonthViewScrollArea | ResourcesMonthView scroll area |
| resourcesMonthViewDayLabelsRow | .mantine-ResourcesSchedule-resourcesMonthViewDayLabelsRow | ResourcesMonthView day labels row |
| resourcesMonthViewCorner | .mantine-ResourcesSchedule-resourcesMonthViewCorner | ResourcesMonthView top-left corner |
| resourcesMonthViewDayLabel | .mantine-ResourcesSchedule-resourcesMonthViewDayLabel | ResourcesMonthView day label |
| resourcesMonthViewDayLabelWeekday | .mantine-ResourcesSchedule-resourcesMonthViewDayLabelWeekday | ResourcesMonthView weekday text inside day label |
| resourcesMonthViewDayLabelNumber | .mantine-ResourcesSchedule-resourcesMonthViewDayLabelNumber | ResourcesMonthView day number inside day label |
| resourcesMonthViewRow | .mantine-ResourcesSchedule-resourcesMonthViewRow | ResourcesMonthView resource row |
| resourcesMonthViewResourceLabel | .mantine-ResourcesSchedule-resourcesMonthViewResourceLabel | ResourcesMonthView resource label |
| resourcesMonthViewRowSlots | .mantine-ResourcesSchedule-resourcesMonthViewRowSlots | ResourcesMonthView day cells container |
| resourcesMonthViewCell | .mantine-ResourcesSchedule-resourcesMonthViewCell | ResourcesMonthView day cell |
| resourcesMonthViewEventWrapper | .mantine-ResourcesSchedule-resourcesMonthViewEventWrapper | ResourcesMonthView event wrapper |
| resourcesMonthViewResizeHandle | .mantine-ResourcesSchedule-resourcesMonthViewResizeHandle | ResourcesMonthView event resize handle |
| resourcesMonthViewInner | .mantine-ResourcesSchedule-resourcesMonthViewInner | ResourcesMonthView inner container |
| resourcesMonthViewGroupColumn | .mantine-ResourcesSchedule-resourcesMonthViewGroupColumn | ResourcesMonthView group label column |
| resourcesMonthViewGroupColumnEmpty | .mantine-ResourcesSchedule-resourcesMonthViewGroupColumnEmpty | ResourcesMonthView empty group column cell |
| moreEventsButton | .mantine-ResourcesSchedule-moreEventsButton | More events button, part of MoreEvents |
| moreEventsList | .mantine-ResourcesSchedule-moreEventsList | More events list, part of MoreEvents |
| moreEventsDropdown | .mantine-ResourcesSchedule-moreEventsDropdown | More events dropdown, part of MoreEvents |
| header | .mantine-ResourcesSchedule-header | ScheduleHeader container |
| headerControl | .mantine-ResourcesSchedule-headerControl | ScheduleHeader control element |
| viewSelect | .mantine-ResourcesSchedule-viewSelect | ViewSelect element |
| monthYearSelectTarget | .mantine-ResourcesSchedule-monthYearSelectTarget | MonthYearSelect target button |
| monthYearSelectDropdown | .mantine-ResourcesSchedule-monthYearSelectDropdown | MonthYearSelect dropdown |
| monthYearSelectControl | .mantine-ResourcesSchedule-monthYearSelectControl | MonthYearSelect control |
| monthYearSelectList | .mantine-ResourcesSchedule-monthYearSelectList | MonthYearSelect list |
| monthYearSelectLabel | .mantine-ResourcesSchedule-monthYearSelectLabel | MonthYearSelect label |


### Keyword Arguments
.. style_props_text::

#### ResourcesSchedule

.. kwargs::ResourcesSchedule
