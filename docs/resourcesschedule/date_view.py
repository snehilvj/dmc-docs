from datetime import date, timedelta

import dash_mantine_components as dmc
from dash import callback, Input, Output
from .data import resources, events

today = date.today()
tomorrow = today + timedelta(days=1)

component = dmc.Box([
    dmc.Text(id="resources-schedule-date-view-out", mb="sm"),
    dmc.Divider(mb="md"),
    dmc.ResourcesSchedule(
        id="resources-schedule-date-view",
        resources=resources,
        events=events,
        date=tomorrow.isoformat(),
        view="week",
        dayViewProps={
            "startTime": "08:00:00",
            "endTime": "18:00:00",
            "startScrollTime": "08:00:00",
        },
        weekViewProps={
            "startTime": "08:00:00",
            "endTime": "18:00:00",
            "startScrollDateTime": f"{today} 08:00:00",
        },
        monthViewProps={
            "startScrollDate": today.isoformat(),
        },
    )
])

@callback(
    Output("resources-schedule-date-view-out", "children"),
    Input("resources-schedule-date-view", "date"),
    Input("resources-schedule-date-view", "view"),
)
def resources_schedule_date_view(date, view):
    return f"Selected date: {date} Selected view: {view}"