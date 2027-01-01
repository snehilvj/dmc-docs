import dash_mantine_components as dmc
from .data import data

component = dmc.JsonViewer(value=data, withLineNumbers=True, defaultExpandDepth=2)