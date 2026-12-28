import dash_mantine_components as dmc
from dash import Input, Output, callback


component = dmc.Box([
    dmc.Button(
        "Start tour",
        id="tour-target-start",
    ),
    dmc.Tour(
        id="tour-target",
        active=False,
        step=0,
        steps=[
            {
                "title": "Welcome",
                "body": (
                    "This step has no target and is displayed "
                    "in the center of the screen."
                ),
            },
            {
                "target": "#tour-target-start",
                "title": "Target step",
                "body": "This step highlights the button.",
            },
            {
                "title": "All done",
                "body": "This final step is also centered with no target.",
            },
        ],
    ),
])


@callback(
    Output("tour-target", "active"),
    Output("tour-target", "step"),
    Input("tour-target-start", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n_clicks):
    return True, 0

