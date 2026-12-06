from dash import  Input, Output, State, callback
import dash_mantine_components as dmc

component = dmc.Box(
    [
        dmc.Button("Show floating window", id="fw-toggle7"),
        dmc.Text(id="fw-position7"),
        dmc.FloatingWindow(
            [
                dmc.Group(
                    [
                        dmc.Text("Current position demo"),
                        dmc.Button("X", size="sm", variant="subtle", color="gray", id="fw-close7"),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Text(
                    "Drag the window to see how the currentPosition prop updates."
                    "Drag the grip icon in the bottom-right corner to see how the currentSize prop updates. ",
                    size="sm",
                ),
                dmc.FloatingWindowResizeHandle(),
            ],
            id="floating-window7",
            w=280,
            p="md",
            withBorder=True,
            shadow="xl",
            style={"cursor": "move"},
            excludeDragHandleSelector="button",
            initialPosition={"top": 300, "left": 20},
            display='none',
            dimensions={
                "initialWidth": 260,
                "maxWidth": 500,
                "minWidth": 230,
                "initialHeight": 260,
                "maxHeight": 400,
                "minHeight": 220,
            },
        ),
    ]
)


@callback(
    Output("fw-position7", "children"),
    Input("floating-window7", "currentPosition"),
    Input("floating-window7", "currentSize"),
)
def set_position(p, s ):
    return f"Current Position: {str(p)}, Current Size: {str(s)}"


@callback(
    Output("floating-window7", "display"),
    Output("fw-toggle7", "children"),
    Input("fw-toggle7", "n_clicks"),
    Input("fw-close7", "n_clicks"),
    State("floating-window7", "display"),
    prevent_initial_call=True,
)
def toggle_window(toggle_clicks, close_clicks, display ):
    if display=='none':
        return "block", "Hide floating window"
    return "none", "Show floating window"

