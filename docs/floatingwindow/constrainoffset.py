from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle3"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Constrain offset demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close3"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text(
                     "This floating window has 30px offset, it cannot move closer that 30px to the edge of the viewport.",
                    size="sm",
                ),
            ],
            id="floating-window3",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            style={"cursor": "move"},
            excludeDragHandleSelector="button",
            initialPosition={"top": 300, "left": 20},
            display='none',
            constrainToViewport=True,
            constrainOffset=30
        ),
    ]
)


@callback(
    Output("floating-window3", "display"),
    Output("fw-toggle3", "children"),
    Input("fw-toggle3", "n_clicks"),
    Input("fw-close3", "n_clicks"),
    State("floating-window3", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):

    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

