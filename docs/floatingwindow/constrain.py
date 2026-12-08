from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle2"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("No Constrain demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close2"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text(
                     "The floating window is not constrained by the viewport, it can move out of bounds.",
                    size="sm",
                ),
            ],
            id="floating-window2",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            style={"cursor": "move"},
            excludeDragHandleSelector="button",
            initialPosition={"top": 300, "left": 20},
            display='none',
            constrainToViewport=False
        ),
    ]
)


@callback(
    Output("floating-window2", "display"),
    Output("fw-toggle2", "children"),
    Input("fw-toggle2", "n_clicks"),
    Input("fw-close2", "n_clicks"),
    State("floating-window2", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):
    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

