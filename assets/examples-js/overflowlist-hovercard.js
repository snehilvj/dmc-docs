
var dmcfuncs = window.dashMantineFunctions = window.dashMantineFunctions || {};

dmcfuncs.renderItemHovercard = (item, index) =>
    window.React.createElement(
        MantineCore.Badge,
        {key: index},
        item
    );

dmcfuncs.renderOverflowHovercard = (items) =>
    window.React.createElement(
        MantineCore.HoverCard,
        {openDelay: 200, closeDelay: 300},
        window.React.createElement(
            MantineCore.HoverCardTarget,
            null,
            window.React.createElement(
                MantineCore.Badge,
                null,
                `+${items.length} more`
            )
        ),
        window.React.createElement(
            MantineCore.HoverCardDropdown,
            null,
            items.map((item, index) =>
                window.React.createElement(
                    "div",
                    {key: index},
                    item
                )
            )
        )
    );