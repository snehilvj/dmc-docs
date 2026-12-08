from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle5"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Drag enable demo", className="drag-handle"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close5"),
                    ],
                    justify="space-between",
                    mb="md",
                    style={"cursor": "move"}
                ),
                dmc.Divider(mb="md"),
                dmc.Text(
                     "This window cannot be dragged",
                    size="sm",
                ),
            ],
            id="floating-window5",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            excludeDragHandleSelector="button",
            dragHandleSelector=".drag-handle",
            enabled=False,
            initialPosition={"top": 300, "left": 20},
            display='none',

        ),
    ]
)


@callback(
    Output("floating-window5", "display"),
    Output("fw-toggle5", "children"),
    Input("fw-toggle5", "n_clicks"),
    Input("fw-close5", "n_clicks"),
    State("floating-window5", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):

    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

