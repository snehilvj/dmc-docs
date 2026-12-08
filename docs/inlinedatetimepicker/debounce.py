import dash_mantine_components as dmc
from dash import Input, Output,  callback


component = dmc.Box(
    [
        dmc.InlineDateTimePicker(
            id="inline-datetime-picker-debounce",
            w=250,
            debounce=2000
        ),
        dmc.Text(id="selected-inline-datetime-debounce"),
    ]
)


@callback(
    Output("selected-inline-datetime-debounce", "children"),
    Input("inline-datetime-picker-debounce", "value")
)
def update_output(value):
    return f"You have selected {value}"
