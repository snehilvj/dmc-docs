import dash_mantine_components as dmc
from dash import callback, Input, Output
from .data_update import data1, data2

component = dmc.Box([
    dmc.Button("update data", id="jsonviewer-update-data", n_clicks=0),
    dmc.Box(id="jsonviewer-update")
])

@callback(
    Output("jsonviewer-update", "children"),
    Input("jsonviewer-update-data", "n_clicks"),
)
def update_data(n_clicks):
    data = data1 if n_clicks % 2 == 0 else data2
    return dmc.JsonViewer(value=data, defaultExpandDepth=2)
