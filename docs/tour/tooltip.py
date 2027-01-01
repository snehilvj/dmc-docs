import dash_mantine_components as dmc
from dash import Input, Output, callback

component = dmc.Box([
    dmc.Center(
        dmc.Button(
            "Start tour",
            id="tour-tooltip-target",
        ),
        mih=360,
    ),
    dmc.Tour(
        id="tour-tooltip",
        active=False,
        step=0,
        steps=[
            {
                "target": "#tour-tooltip-target",
                "title": "Bottom",
                "body": "Tooltip positioned at the bottom.",
                "position": "bottom",
            },
            {
                "target": "#tour-tooltip-target",
                "title": "Top",
                "body": "Tooltip positioned at the top.",
                "position": "top",
            },
            {
                "target": "#tour-tooltip-target",
                "title": "Left",
                "body": "Tooltip positioned at the left.",
                "position": "left",
            },
            {
                "target": "#tour-tooltip-target",
                "title": "Right",
                "body": "Tooltip positioned at the right.",
                "position": "right",
            },
            {
                "target": "#tour-tooltip-target",
                "title": "Center",
                "body": "Tooltip positioned over the center of the target.",
                "position": "center",
            },
        ],
    ),
])


@callback(
    Output("tour-tooltip", "active"),
    Output("tour-tooltip", "step"),
    Input("tour-tooltip-target", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n_clicks):
    return True, 0
