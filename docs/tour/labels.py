import dash_mantine_components as dmc
from dash import Input, Output, callback

component = dmc.Box([
    dmc.Group([
        dmc.Button("Primer objetivo", id="tour-labels-target-1"),
        dmc.TextInput(
            id="tour-labels-target-2",
            placeholder="Segundo objetivo",
        ),
    ]),
    dmc.Button("Iniciar recorrido", id="tour-labels-start", mt="md"),
    dmc.Tour(
        id="tour-labels",
        active=False,
        step=0,
        labels={
            "next": "Siguiente",
            "back": "Anterior",
            "skip": "Omitir",
            "close": "Cerrar",
        },
        steps=[
            {
                "target": "#tour-labels-target-1",
                "title": "Paso 1",
                "body": "Este es el primer paso del recorrido.",
            },
            {
                "target": "#tour-labels-target-2",
                "title": "Paso 2",
                "body": "Este es el segundo paso del recorrido.",
            },
        ],
    ),
])


@callback(
    Output("tour-labels", "active"),
    Output("tour-labels", "step"),
    Input("tour-labels-start", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n_clicks):
    return True, 0
