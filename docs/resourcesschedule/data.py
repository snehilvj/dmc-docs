from datetime import date, timedelta

today = date.today()
tomorrow = today + timedelta(days=1)
next_week = today + timedelta(days=5)

resources = [
    {"id": "tokyo", "label": "Meeting room: Tokyo"},
    {"id": "paris", "label": "Meeting room: Paris"},
    {"id": "new-york", "label": "Meeting room: New York"},
    {"id": "london", "label": "Meeting room: London"},
]

events = [
    {
        "id": 1,
        "title": "Team Standup",
        "start": f"{today} 09:00:00",
        "end": f"{today} 09:30:00",
        "color": "blue",
        "resourceId": "tokyo",
    },
    {
        "id": 2,
        "title": "Sprint Planning",
        "start": f"{today} 10:00:00",
        "end": f"{today} 11:30:00",
        "color": "green",
        "resourceId": "tokyo",
    },
    {
        "id": 3,
        "title": "Client Call",
        "start": f"{today} 09:30:00",
        "end": f"{today} 10:30:00",
        "color": "violet",
        "resourceId": "paris",
    },
    {
        "id": 4,
        "title": "Design Review",
        "start": f"{tomorrow} 13:00:00",
        "end": f"{tomorrow} 14:00:00",
        "color": "orange",
        "resourceId": "paris",
    },
    {
        "id": 5,
        "title": "1:1 Meeting",
        "start": f"{today} 11:00:00",
        "end": f"{today} 11:30:00",
        "color": "cyan",
        "resourceId": "new-york",
    },
    {
        "id": 6,
        "title": "Workshop",
        "start": f"{next_week} 14:00:00",
        "end": f"{next_week} 16:00:00",
        "color": "pink",
        "resourceId": "new-york",
    },
    {
        "id": 7,
        "title": "Architecture Review",
        "start": f"{today} 10:00:00",
        "end": f"{today} 11:00:00",
        "color": "red",
        "resourceId": "london",
    },
    {
        "id": 8,
        "title": "Retrospective",
        "start": f"{tomorrow} 15:00:00",
        "end": f"{tomorrow} 16:00:00",
        "color": "grape",
        "resourceId": "london",
    },
]
