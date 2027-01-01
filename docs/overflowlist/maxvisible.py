import dash_mantine_components as dmc
from .data import data


component = dmc.Box(
    dmc.OverflowList(
        data=data,
        gap=4,
        renderOverflow={"function": "renderOverflow"},
        renderItem={"function": "renderItem"},
        maxVisibleItems=5,
    ),
    style={"resize": "horizontal", "overflow": "auto", "maxWidth": 800}
)
