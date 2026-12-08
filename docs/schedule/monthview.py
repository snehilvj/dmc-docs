from datetime import datetime, timedelta
import dash_mantine_components as dmc

today = datetime.now().date()

events = [
    {
        "id": 1,
        "title": "Team Meeting",
        "start": f"{today} 09:00:00",
        "end": f"{today} 10:30:00",
        "color": "blue",
    },
    {
        "id": 2,
        "title": "Project Deadline",
        "start": f"{today + timedelta(days=5)} 00:00:00",
        "end": f"{today + timedelta(days=6)} 00:00:00",
        "color": "red",
    },
]

component = dmc.Schedule(
    events=events,
    date=today,
    view="month",
)