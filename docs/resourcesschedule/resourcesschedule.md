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


Use `ResourcesSchedule` for events organized  by resources such as rooms, employees, or equipment

`ResourcesSchedule` is a wrapper component that combines `ResourcesDayView`, `ResourcesWeekView`, and `ResourcesMonthView`
into a single component with view switching. It manages the current view and date state, passing
common props to all three views automatically.

.. exec::docs.resourcesschedule.usage


.. sourcetabs::docs/resourcesschedule/data.py, docs/resourcesschedule/usage.py
    :defaultExpanded: true
    :withExpandedButton: true

###  Date and View

Use the `date` and `view` prop to set the initial date and view, or update it in a callback.

This example starts the resource schedule in the week view by setting `view="week"`.

.. exec::docs.resourcesschedule.date_view

### Event click data
Use the `eventClickData` prop to access the event data when a user clicks an event in the calendar. 

This example displays the complete event data in a modal.


.. exec::docs.resourcesschedule.eventclickdata


### Events, labels, and locale

For more details and examples on event data, labels, and localization, see the [Schedule](/components/schedule) documentation and the
upstream Mantine documentation.

### View-specific props

Use `dayViewProps`, `weekViewProps`, and `monthViewProps`  to pass props to the corresponding view component.

For examples and more information on the props available, see the Mantine docs for each view component:

* [ResourcesDayView](https://mantine.dev/schedule/resources-day-view/) - Single day with time slots
* [ResourcesWeekView](https://mantine.dev/schedule/resources-week-view/) - Full week with time slots
* [ResourcesMonthView](https://mantine.dev/schedule/resources-month-view/) - Calendar month grid

#### Resources Day View

The day view displays resources as rows and time slots as columns. Events are assigned to resources using the `resourceId` property in the event data.

The following options are available:

- Time range and intervals: Use `startTime` and `endTime` to set the visible time range. Set `intervalMinutes` to control the time slot size. Intervals can be set in minute increments that divide evenly into an hour, or in whole-hour increments such as 120 or 240 minutes.

- Initial scroll position: Use `startScrollTime` to set the initial horizontal scroll position.
- Resource groups: Use `groups` to organize resources under labeled headers. Group labels appear in a separate column to the left of resource labels. Use `groupLabelWidth` to control the width of this column.
- All-day events: Events spanning an entire day are displayed as full-width bars at the top of the resource row. Multiple all-day events stack vertically.
- Background events: Events with `display="background"` shade the entire resource row for their duration. Set `withInteractiveBackgroundEvents` to make them clickable.
- Business hours: Use `businessHours` to define the business hours range and `highlightBusinessHours` to visually distinguish business hours from non-business hours.
- Current time indicator: Set `withCurrentTimeIndicator` to display a line at the current time. Use `withCurrentTimeBubble` to show or hide the time label.
- Event overflow: Use `maxEventsPerTimeSlot` to limit the number of visible events in a time slot. Additional events are accessible through a "+more" indicator. Use `moreEventsProps` to customize the indicator.
- Layout: Use `slotWidth` to control the width of time slot columns and `rowHeight` to control the height of resource rows. Use `scrollAreaProps` to customize the scroll area.
- Localization: Use `locale` to set the date formatting locale, `slotLabelFormat` and `headerFormat` to customize date and time labels, and `labels` to override UI text.
- Static mode: Set `mode="static"` to disable interactions.

#### Resources Week View

The week view displays resources as rows and days of the week as columns, with time slots within each day. Events are assigned to resources using the `resourceId` property in the event data.

The view supports two layouts:

- Time layout: Displays events positioned within time slots across the week. Each day has a time axis, making it easy to compare resource schedules throughout the week.

- Days layout: Set `layout="days"` to display one cell per resource per day, with events stacked within each cell. This provides a more compact overview of the week's events without displaying individual time slots.

The following options are available:

- Time range and intervals: Use `startTime` and `endTime` to set the visible time range. Set `intervalMinutes` to control the time slot size. Intervals can be set in minute increments that divide evenly into an hour, or in whole-hour increments such as 120 or 240 minutes.

- Initial scroll position: Use `startScrollDateTime` to set the initial scroll position in the time layout, or `startScrollDate` in the days layout.
- Resource groups: Use `groups` to organize resources under labeled headers. Group labels appear in a separate column to the left of resource labels. Use `groupLabelWidth` to control the width of this column.
- All-day events: Events spanning an entire day are displayed as full-width bars within their day column. Multiple all-day events stack vertically. Background all-day events shade the entire day column.
- Background events: Events with `display="background"` shade the time slots they cover in the time layout. Set `withInteractiveBackgroundEvents` to make them clickable. In the days layout, background events are displayed like regular events.
- Business hours: Use `businessHours` to define the business hours range and `highlightBusinessHours` to visually distinguish business hours from non-business hours.
- Current time indicator: Set `withCurrentTimeIndicator` to display a line at the current time. Use `withCurrentTimeBubble` to show or hide the time label. The indicator is available in the time layout only.
- Week configuration: Use `firstDayOfWeek` to set the first day of the week, `withWeekendDays` to show or hide weekend columns, and `weekdayFormat` to customize weekday labels. Use `weekLabelFormat` to customize the week date range displayed in the header.
- Event overflow: Use `maxEventsPerTimeSlot` to limit the number of visible events in a time slot or day cell. Additional events are accessible through a "+more" indicator. Use `moreEventsProps` to customize the indicator.
- Layout and sizing: Use `slotWidth` to control the width of time slot columns in the time layout, `dayWidth` to control day column widths in the days layout, and `rowHeight` to control resource row heights. Use `scrollAreaProps` to customize the scroll area.
- Localization: Use `locale` to set the date formatting locale and `labels` to override UI text.
- Static mode: Set `mode="static"` to disable interactions.

#### Resources Month View

The month view displays a calendar grid with resources as rows and days as columns. Each day contains separate lanes for its resources, with events displayed in the lane corresponding to their assigned resource. This makes it easy to compare resource utilization throughout the month.

The following options are available:

- Resource groups: Use `groups` to organize resources under labeled headers. Group labels appear in a separate column to the left of resource labels. Use `groupLabelWidth` to control the width of this column.

- Weekend visibility: Set `withWeekendDays` to `false` to hide weekend columns. Use `weekendDays` to specify which days are considered weekends.
- Initial scroll position: Use `startScrollDate` to set the date displayed in the scroll area on initial render.
- Column and row sizing: Use `dayWidth` to control the width of day columns and `rowHeight` to control the height of resource rows.
- Event overflow: Use `maxEventsPerTimeSlot` to limit the number of visible events in each resource's day cell. Additional events are accessible through a "+N more" indicator, which opens a list of all events for that day. Use `moreEventsProps` to customize the dropdown, including displaying it as a modal instead of a popover.
- Recurring events: Recurring events are automatically expanded for the visible month. Recurrence rules, exceptions, and modified instances are supported.
- Highlight today: Set `highlightToday` to visually distinguish the current day.
- Localization: Use `locale` to set the date formatting locale and `labels` to override UI text. Use `weekdayFormat` to customize weekday labels.
- Header: Set `withHeader` to `false` to hide the default header and provide a custom header.
- Static mode: Set `mode="static"` to disable interactions.


### Limitations 

Some interactive features available in the Mantine components are not currently supported by DMC. These include event
drag and drop, event resizing, external drag and drop, and drag-to-select time slots.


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
