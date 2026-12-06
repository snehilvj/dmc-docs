from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Usage demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text(
                    "This is a floating window. You can drag it around.",
                    size="sm",
                ),
            ],
            id="floating-window",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            style={"cursor": "move"},
            excludeDragHandleSelector="button",
            initialPosition={"top": 300, "left": 20},
            display='none'
        ),
    ]
)


@callback(
    Output("floating-window", "display"),
    Output("fw-toggle", "children"),
    Input("fw-toggle", "n_clicks"),
    Input("fw-close", "n_clicks"),
    State("floating-window", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):
    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

