import dash_mantine_components as dmc

component = dmc.Tabs(
    [
        dmc.TabsList(
            dmc.Scroller(
                [
                    dmc.TabsTab("First tab", value="tab-1"),
                    dmc.TabsTab("Second tab", value="tab-2"),
                    dmc.TabsTab("Third tab", value="tab-3"),
                    dmc.TabsTab("Fourth tab", value="tab-4"),
                    dmc.TabsTab("Fifth tab", value="tab-5"),
                    dmc.TabsTab("Sixth tab", value="tab-6"),
                    dmc.TabsTab("Seventh tab", value="tab-7"),
                    dmc.TabsTab("Eighth tab", value="tab-8"),
                    dmc.TabsTab("Ninth tab", value="tab-9"),
                    dmc.TabsTab("Tenth tab", value="tab-10"),
                ]
            )
        )
    ],
    value="tab-1",
    w=500
)