from datetime import datetime, timedelta
import dash_mantine_components as dmc

this_year = datetime.now().year

events = [
    {
        "id": 1,
        "title": "New Year",
        "start": f"{this_year}-01-01 00:00:00",
        "end": f"{this_year}-01-02 00:00:00",
        "color": "blue",
    },
    {
        "id": 2,
        "title": "Spring Event",
        "start": f"{this_year}-03-15 00:00:00",
        "end": f"{this_year}-03-16 00:00:00",
        "color": "green",
    },
]

component = dmc.Schedule(
    events=events,
    date=datetime.now().date(),
    view="year",
)