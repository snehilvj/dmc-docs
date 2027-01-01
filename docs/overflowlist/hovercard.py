import dash_mantine_components as dmc
from .data import data


component = dmc.Box(
    dmc.OverflowList(
        data=data,
        gap=4,
        renderOverflow={"function": "renderOverflowHovercard"},
        renderItem={"function": "renderItemHovercard"},
        maxRows=2,
    ),
    style={"resize": "horizontal", "overflow": "auto", "maxWidth": 500}
)
