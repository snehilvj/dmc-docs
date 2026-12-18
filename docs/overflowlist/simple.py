import dash_mantine_components as dmc

component = dmc.Box(
    dmc.OverflowList(
        data=[f"Item {i},  " for i in range(1, 20)],
        gap="lg"
    ),
    style={"resize": "horizontal", "overflow": "auto", "maxWidth": 600}
)
