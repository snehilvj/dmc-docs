import dash_mantine_components as dmc
from dash import  Input, Output, callback

component = dmc.Box([
    dmc.Group(
        [
            dmc.Button("First target", id="tour-beacon-target-1"),
            dmc.TextInput(
                id="tour-beacon-target-2",
                placeholder="Second target",
            ),
            dmc.Button(
                "Third target",
                id="tour-beacon-target-3",
                variant="outline",
            ),
        ]
    ),
    dmc.Button(
        "Start beacon tour",
        id="tour-beacon-toggle",
        mt="md",
    ),
    dmc.Tour(
        id="tour-beacon",
        active=False,
        step=-1,
        mode="beacon",
        color="teal",
        steps=[
            {
                "target": "#tour-beacon-target-1",
                "title": "Beacon 1",
                "body": "Click the beacon to see this tooltip.",
            },
            {
                "target": "#tour-beacon-target-2",
                "title": "Beacon 2",
                "body": "This is the second beacon tooltip.",
            },
            {
                "target": "#tour-beacon-target-3",
                "title": "Beacon 3",
                "body": "This is the third beacon tooltip.",
            },
        ],
    ),
])


@callback(
    Output("tour-beacon", "active"),
    Output("tour-beacon-toggle", "children"),
    Input("tour-beacon-toggle", "n_clicks"),
    prevent_initial_call=True,
)
def toggle_beacon_tour(n_clicks):
    active = n_clicks % 2 == 1
    return active, "End beacon tour" if active else "Start beacon tour"
