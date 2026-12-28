# Example for dash-ag-grid<=33.0.0
from pathlib import Path

import dash_ag_grid as dag
import pandas as pd
from dash import callback, Input, Output

df = pd.read_csv(Path(__file__).resolve().parents[2] / "data" / "space-mission-data.csv")

component = dag.AgGrid(
    rowData=df.to_dict("records"),
    columnDefs=[{"field": i} for i in df.columns],
    id="theme-switch-dag31"
)

@callback(
    Output("theme-switch-dag31", "className"),
    Input("docs-color-scheme-switch", "checked")
)
def update_theme(switch_on):
    return "ag-theme-alpine-dark" if switch_on else "ag-theme-alpine"