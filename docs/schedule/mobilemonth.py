from datetime import date
import dash_mantine_components as dmc

events = [
    {
        "id": 1,
        "title": "Team Meeting",
        "start": "2027-05-05 09:00:00",
        "end": "2027-05-05 10:00:00",
        "color": "blue",
    },
    {
        "id": 2,
        "title": "Project Review",
        "start": "2027-05-05 14:00:00",
        "end": "2027-05-05 15:30:00",
        "color": "green",
    },
    {
        "id": 3,
        "title": "Conference",
        "start": "2027-05-10 00:00:00",
        "end": "2027-05-12 00:00:00",
        "color": "violet",
    },
]

component = dmc.Schedule(
    id="schedule-mobilemonth",
    events=events,
    date="2027-05-05",
    view="month",
    layout="responsive",
    mobileMonthViewProps= {"defaultSelectedDate":"2027-05-05"},
    w=400,
)