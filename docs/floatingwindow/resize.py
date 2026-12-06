from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle8"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Resize demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close8"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text("This is a floating window. You can drag it around.", fz="sm"),
                dmc.Text(
                    "Drag the grip icon in the bottom-right corner to resize. "
                    "Use Arrow keys when the handle is focused: "
                    "Left/Right for width, Up/Down for height.",
                    fz="sm",
                ),
                dmc.FloatingWindowResizeHandle()
            ],
            id="floating-window8",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            style={"cursor": "move"},
            excludeDragHandleSelector="button",
            initialPosition={"top": 300, "left": 20},
            display='none',
            constrainOffset=40,
            dimensions={
                "initialWidth": 280,
                "maxWidth": 500,
                "minWidth": 240,
                "initialHeight": 260,
                "maxHeight": 400,
                "minHeight": 240,
            },
        ),
    ]
)

@callback(
    Output("floating-window8", "display"),
    Output("fw-toggle8", "children"),
    Input("fw-toggle8", "n_clicks"),
    Input("fw-close8", "n_clicks"),
    State("floating-window8", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):
    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

