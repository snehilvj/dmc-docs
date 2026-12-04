import dash_mantine_components as dmc
from dash import Input, Output, State, callback


component = dmc.Box(
    [
        dmc.InlineDateTimePicker(
            id="inline-datetime-picker-submit",
            w=250,
        ),
        dmc.Text(id="selected-inline-datetime-submit"),
    ]
)


@callback(
    Output("selected-inline-datetime-submit", "children"),
    Input("inline-datetime-picker-submit", "n_submit"),
    State("inline-datetime-picker-submit", "value")
)
def update_output(n, value):
    return f"You have selected {value}"
