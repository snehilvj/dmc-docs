from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle4"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Drag handle demo", className="drag-handle"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close4"),
                    ],
                    justify="space-between",
                    mb="md",
                    style={"cursor": "move"}
                ),
                dmc.Divider(mb="md"),
                dmc.Text(
                     "Drag floating window around with drag handle element.",
                    size="sm",
                ),
            ],
            id="floating-window4",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            excludeDragHandleSelector="button",
            dragHandleSelector=".drag-handle",
            initialPosition={"top": 300, "left": 20},
            display='none',

        ),
    ]
)


@callback(
    Output("floating-window4", "display"),
    Output("fw-toggle4", "children"),
    Input("fw-toggle4", "n_clicks"),
    Input("fw-close4", "n_clicks"),
    State("floating-window4", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):

    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

