from datetime import date
import dash_mantine_components as dmc
from .data import resources, events

today = date.today()

component = dmc.ResourcesSchedule(
    id="resources-schedule",
    date=today.isoformat(),
    resources=resources,
    events=events,
    view="month",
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

