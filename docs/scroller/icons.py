import dash_mantine_components as dmc
from dash_iconify import DashIconify

component = dmc.Scroller(
    dmc.Group(
        [
            dmc.Badge(
                f"Badge {i + 1}",
                variant="light",
                size="lg",
                flex="none"
            )
            for i in range(20)
        ],
        gap="xs",
        wrap="nowrap",
    ),
    w=500,
    startControlIcon=DashIconify(icon="tabler:arrow-left", width=16),
    endControlIcon=DashIconify(icon="tabler:arrow-right", width=16),
)