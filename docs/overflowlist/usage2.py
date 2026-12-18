import dash_mantine_components as dmc

data = [
    {"value": "1", "label": "Apple"},
    {"value": "2", "label": "Banana"},
    {"value": "3", "label": "Cherry"},
    {"value": "4", "label": "Date"},
    # other items
]


component = dmc.Box(
    dmc.OverflowList(
        data=data,
        gap=4,
        renderOverflow={"function": "renderOverflow2"},
        renderItem={"function": "renderItem2"},
    ),
    style={"resize": "horizontal", "overflow": "auto", "maxWidth": 600}
)
