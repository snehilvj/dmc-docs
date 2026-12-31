import dash_mantine_components as dmc
from dash import  callback, Input, Output
from .data import data

component = dmc.Box([
    dmc.Text(id="jsonviewer-selected-out"),
    dmc.JsonViewer(
        id="jsonviewer-selected",
        value=data,
        defaultExpandDepth=3,
    ),
])

@callback(
    Output("jsonviewer-selected-out", "children"),
    Input("jsonviewer-selected", "selectedPath"),
    Input("jsonviewer-selected", "selectedValue")
)
def render_path(path, value):
    return f"You selected: path: {path} value: {value}"
