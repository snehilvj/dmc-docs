import dash_mantine_components as dmc
from .data import data

def serialize_path(segments):
    return "\0".join(str(segment) for segment in segments)

highlight_items = {
    serialize_path(["user", "name"]): "added",
    serialize_path(["user", "address", "city"]): "removed",
}

component = dmc.JsonViewer(
    value=data,
    highlightItems=highlight_items,
    defaultExpandDepth=3
)
