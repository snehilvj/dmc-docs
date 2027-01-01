import json
from datetime import date
import dash_mantine_components as dmc
from dash import Input, Output, callback
from .data import resources, events

today = date.today()

component = dmc.Box([
    dmc.ResourcesSchedule(
        id="resources-schedule-clickdata",
        resources=resources,
        events=events,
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
    ),
    dmc.Modal(
        id="resources-event-modal",
        title="Event details",
        centered=True,
        children=dmc.CodeHighlight(
            id="resources-event-data",
            language="json",
            code="{}",
        ),
    ),
])


@callback(
    Output("resources-event-modal", "opened"),
    Output("resources-event-data", "code"),
    Input("resources-schedule-clickdata", "eventClickData"),
    prevent_initial_call=True,
)
def show_resource_event(event):
    if not event:
        return False, "{}"
    return True, json.dumps(event, indent=2, default=str)