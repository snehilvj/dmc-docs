import dash_mantine_components as dmc
from dash import Input, Output,  callback


component = dmc.Box(
    [
        dmc.InlineDateTimePicker(
            id="inline-datetime-picker",
            w=250,
        ),
        dmc.Text(id="selected-inline-datetime"),
    ]
)


@callback(Output("selected-inline-datetime", "children"), Input("inline-datetime-picker", "value"))
def update_output(d):
    return f"You have selected {d}"
