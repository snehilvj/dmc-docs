import dash_mantine_components as dmc
from dash import Input, Output,  callback


component = dmc.Box([
    dmc.Group(
        [
            dmc.Button("First target", id="tour-target-1"),
            dmc.TextInput(id="tour-target-2", placeholder="Second target"),
            dmc.Button(
                "Third target",
                id="tour-target-3",
                variant="outline",
            ),
        ]
    ),
    dmc.Button("Start tour", id="start-tour", mt="md"),
    dmc.Tour(
        id="tour-usage",
        active=False,
        step=0,
        steps=[
            {
                "target": "#tour-target-1",
                "title": "Step 1",
                "body": "This is the first step of the tour.",
            },
            {
                "target": "#tour-target-2",
                "title": "Step 2",
                "body": "This is the second step of the tour.",
            },
            {
                "target": "#tour-target-3",
                "title": "Step 3",
                "body": "This is the third and final step.",
            },
        ],
    ),
])


@callback(
    Output("tour-usage", "active"),
    Output("tour-usage", "step"),
    Input("start-tour", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n_clicks):
    return True, 0

