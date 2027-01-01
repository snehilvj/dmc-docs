import dash_mantine_components as dmc
from dash import  callback, Input, Output
from .data import data

component = dmc.Box([
    dmc.Text(id="jsonviewer-out"),
    dmc.JsonViewer(
        id="jsonviewer-path",
        value=data,
        withControls=True,
    ),
])

@callback(
    Output("jsonviewer-out", "children"),
    Input("jsonviewer-path", "expandedPaths")
)
def render_path(expandedPath):
    return f"expandedPath: {expandedPath}"

