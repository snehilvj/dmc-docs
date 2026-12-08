from dash import  Input, Output, State, callback, no_update
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle6"),
        dmc.Button("Set position to bottom right", id="fw-bottom-right6", ml="sm"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Set position demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close6"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text(
                    "You can set the position prop in a callback",
                    size="sm",
                ),
            ],
            id="floating-window6",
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
    Output("floating-window6", "position"),
    Input("fw-bottom-right6", "n_clicks"),
    State("floating-window6", "display"),
    prevent_initial_call=True,
)
def set_position(n, display ):
    if display != "block":
        return no_update
    return {"bottom": 40, "right": 40}


@callback(
    Output("floating-window6", "display"),
    Output("fw-toggle6", "children"),
    Input("fw-toggle6", "n_clicks"),
    Input("fw-close6", "n_clicks"),
    State("floating-window6", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):
    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

