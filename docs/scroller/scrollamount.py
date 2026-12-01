import dash_mantine_components as dmc

component = dmc.Scroller(
    dmc.Group(
        [
            dmc.Badge(f"Badge {i + 1}", variant="light", size="lg", flex="none",)
            for i in range(20)
        ],
        gap="xs",
        wrap="nowrap",
    ),
    w=500,
    scrollAmount=400
)