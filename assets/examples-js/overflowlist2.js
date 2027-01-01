var dmcfuncs = window.dashMantineFunctions = window.dashMantineFunctions || {};
var dmc= window.dash_mantine_components

dmcfuncs.renderOverflow2 = (items) =>
    window.React.createElement(
        dmc.Badge,
        null,
        `+${items.length} more`
    );

dmcfuncs.renderItem2 = (item) =>
    window.React.createElement(
        dmc.Badge,
        {key: item.value},
        item.label
    );