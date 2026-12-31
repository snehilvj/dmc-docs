import plotly.express as px
import dash_mantine_components as dmc

df = px.data.gapminder()

fig = px.line(
    df,
    x="year",
    y="lifeExp",
    color="country",
    line_group="country",
)

component = dmc.JsonViewer(
    value=fig.to_dict(),
    defaultExpandDepth=2,
    maxDisplayLength=10,
    groupArraysAfterLength=50,
)