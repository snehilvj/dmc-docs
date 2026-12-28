import dash_mantine_components as dmc
from dash import callback, Input, Output

target = dmc.Box(
    [
        dmc.Group(
            [
                dmc.Button("First target", id="tour-overlay-target-1"),
                dmc.Button(
                    "Second target",
                    id="tour-overlay-target-2",
                    variant="light",
                ),
            ]
        ),
        dmc.Button("Start tour", id="tour-overlay-start", mt="md"),
        dmc.Tour(
            id="tour-overlay",
            active=False,
            step=0,
            steps=[
                {
                    "target": "#tour-overlay-target-1",
                    "title": "First step",
                    "body": "This is the first step of the tour.",
                },
                {
                    "target": "#tour-overlay-target-2",
                    "title": "Second step",
                    "body": "This is the second step of the tour.",
                },
            ],
        ),
    ]
)

controls = dmc.Stack([
    dmc.Switch(label="withOverlay",id="tour-withOverlay", checked=True),
    dmc.Switch(label="withOverlayInteraction",id="tour-withOverlayInteraction", checked=False),
    dmc.Switch(label="closeOnOverlayClick",id="tour-closeOnOverlayClick", checked=False),
    dmc.Switch(label="closeOnEscape",id="tour-closeOnEscape", checked=True),
    dmc.Switch(label="withCloseButton",id="tour-withCloseButton", checked=True),
])

component = dmc.Grid([
    dmc.GridCol(dmc.Center(target),p=20),
    dmc.GridCol(
        dmc.Stack(controls, gap="md", maw="100%", w=240, p=20),
        span="content",
    )],
    align="center",
)

@callback(
    Output("tour-overlay", "active"),
    Output("tour-overlay", "step"),
    Input("tour-overlay-start", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n_clicks):
    return True, 0

@callback(
    Output("tour-overlay", "withOverlay"),
    Output("tour-overlay", "withOverlayInteraction"),
    Output("tour-overlay", "closeOnOverlayClick"),
    Output("tour-overlay", "closeOnEscape"),
    Output("tour-overlay", "withCloseButton"),
    Input("tour-withOverlay", "checked"),
    Input("tour-withOverlayInteraction", "checked"),
    Input("tour-closeOnOverlayClick", "checked"),
    Input("tour-closeOnEscape", "checked"),
    Input("tour-withCloseButton", "checked"),
    prevent_initial_call=True,
)
def update(s1,s2,s3,s4,s5):
    return s1, s2, s3, s4, s5
