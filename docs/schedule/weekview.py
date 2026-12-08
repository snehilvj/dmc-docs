from datetime import datetime, timedelta
import dash_mantine_components as dmc

today = datetime.now().date()
tomorrow = today + timedelta(days=1)

# Monday of the current week
week_start = today - timedelta(days=today.weekday())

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
        "start": f"{tomorrow} 11:00:00",
        "end": f"{tomorrow} 12:00:00",
        "color": "green",
    },
    {
        "id": 3,
        "title": "Code Review",
        "start": f"{today} 14:00:00",
        "end": f"{today} 15:00:00",
        "color": "violet",
    },
    {
        "id": 4,
        "title": "Company Holiday",
        "start": f"{week_start} 00:00:00",
        "end": f"{week_start + timedelta(days=2)} 00:00:00",
        "color": "red",
    },
    {
        "id": 5,
        "title": "Release Day",
        "start": f"{week_start} 00:00:00",
        "end": f"{week_start + timedelta(days=2)} 00:00:00",
        "color": "orange",
    },
]

component = dmc.Schedule(
    events=events,
    date=today,
    view="week",
    weekViewProps={
        "startTime": "08:00:00",
        "endTime": "18:00:00",
    },
)