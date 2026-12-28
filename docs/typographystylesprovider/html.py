
from pathlib import Path

from dash import html

import dash_mantine_components as dmc
import pandas as pd

df = pd.read_csv(Path(__file__).resolve().parents[2] / "data" / "solar.csv")

def generate_table(dataframe, max_rows=10):
    return html.Table([
        html.Thead(
            html.Tr([html.Th(col) for col in dataframe.columns])
        ),
        html.Tbody([
            html.Tr([
                html.Td(dataframe.iloc[i][col]) for col in dataframe.columns
            ]) for i in range(min(len(dataframe), max_rows))
        ])
    ])

component = html.Div(
    [
        html.Div([
            html.H4("Example without Typography"),
            generate_table(df),
        ], style={"marginBottom": 36}),

        dmc.Typography([
            html.H4("Example with Typography"),
            generate_table(df),
        ]),
    ]
)
