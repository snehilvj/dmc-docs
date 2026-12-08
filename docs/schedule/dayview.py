from datetime import datetime
import dash_mantine_components as dmc

today = datetime.now().date()

events = [
    {
        "id": 1,
        "title": "Morning Standup",
        "start": f"{today} 09:00:00",
        "end": f"{today} 09:30:00",
        "color": "blue",
    },
    {
        "id": 2,
        "title": "Team Meeting",
        "start": f"{today} 11:00:00",
        "end": f"{today} 12:00:00",
        "color": "green",
    },
    {
        "id": 3,
        "title": "Code Review",
        "start": f"{today} 14:00:00",
        "end": f"{today} 15:00:00",
        "color": "violet",
    },
]

component = dmc.Schedule(
    events=events,
    date=today,
    view="day",
    dayViewProps={
        "startTime": "08:00:00",
        "endTime": "18:00:00",
    },
)