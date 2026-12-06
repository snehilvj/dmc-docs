from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle9"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Lock axis demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close9"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text(
                    "This floating window sets axis=y, so it can be dragged only vertically.",
                    size="sm",
                ),
            ],
            id="floating-window9",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            style={"cursor": "move"},
            excludeDragHandleSelector="button",
            initialPosition={"top": 300, "left": 20},
            display='none',
            axis="y"
        ),
    ]
)


@callback(
    Output("floating-window9", "display"),
    Output("fw-toggle9", "children"),
    Input("fw-toggle9", "n_clicks"),
    Input("fw-close9", "n_clicks"),
    State("floating-window9", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):
    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

