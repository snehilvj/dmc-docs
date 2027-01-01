import dash_mantine_components as dmc
from .data import data

component = dmc.JsonViewer(value=data, withCopy=True, withCopyButton=True, defaultExpandDepth=2)