var dmcfuncs = window.dashMantineFunctions = window.dashMantineFunctions || {};
var dmc= window.dash_mantine_components

dmcfuncs.renderOverflow = (items) =>
    window.React.createElement(
        dmc.Badge,
        null,
        `+${items.length} more`
    );

dmcfuncs.renderItem = (item) =>
    window.React.createElement(
        dmc.Badge,
        null,
        item
    );