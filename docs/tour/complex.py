import dash_mantine_components as dmc
from dash_iconify import DashIconify
from dash import  Input, Output, callback


component = dmc.Box(
    [
        dmc.Card(
            [
                dmc.Group(
                    [
                        dmc.Group(
                            [
                                dmc.Avatar(
                                    "JD",
                                    id="tour-complex-avatar",
                                    color="blue",
                                    radius="xl",
                                ),
                                dmc.Stack(
                                    [
                                        dmc.Text("John Doe", size="sm", fw=500),
                                        dmc.Text("Admin", size="xs", c="dimmed"),
                                    ],
                                    gap=0,
                                ),
                            ]
                        ),
                        dmc.Group(
                            [
                                dmc.TextInput(
                                    id="tour-complex-search",
                                    placeholder="Search...",
                                    size="xs",
                                    leftSection=DashIconify(icon="ph:magnifying-glass"),
                                    w=200,
                                ),
                                dmc.Indicator(
                                    dmc.ActionIcon(
                                        DashIconify(icon="ph:bell"),
                                        variant="default",
                                        size="lg",
                                    ),
                                    id="tour-complex-notifications",
                                    processing=True,
                                ),
                                dmc.ActionIcon(
                                    DashIconify(icon="ph:gear-six"),
                                    id="tour-complex-settings",
                                    variant="default",
                                    size="lg",
                                ),
                            ],
                            gap="xs",
                        ),
                    ],
                    justify="space-between",
                    mb="md",
                ),
                dmc.Tabs(
                    [
                        dmc.TabsList(
                            [
                                dmc.TabsTab("Overview", value="overview"),
                                dmc.TabsTab("Analytics", value="analytics"),
                                dmc.TabsTab("Reports", value="reports"),
                                dmc.TabsTab("Settings", value="settings"),
                            ]
                        )
                    ],
                    id="tour-complex-tabs",
                    value="overview",
                    mb="md",
                ),
                dmc.ScrollArea(
                    dmc.Stack(
                        [
                            dmc.Group(
                                [
                                    dmc.Text("Recent activity", fw=500),
                                    dmc.Badge(
                                        "12 new",
                                        id="tour-complex-badge",
                                        variant="light",
                                        color="green",
                                    ),
                                ],
                                justify="space-between",
                            ),
                            dmc.Table(
                                [
                                    dmc.TableThead(
                                        dmc.TableTr(
                                            [
                                                dmc.TableTh("User"),
                                                dmc.TableTh("Action"),
                                                dmc.TableTh("Status"),
                                            ]
                                        )
                                    ),
                                    dmc.TableTbody(
                                        [
                                            dmc.TableTr(
                                                [
                                                    dmc.TableTd("Alice"),
                                                    dmc.TableTd("Created project"),
                                                    dmc.TableTd(
                                                        dmc.Badge(
                                                            "Complete",
                                                            color="green",
                                                            variant="light",
                                                            size="sm",
                                                        )
                                                    ),
                                                ]
                                            ),
                                            dmc.TableTr(
                                                [
                                                    dmc.TableTd("Bob"),
                                                    dmc.TableTd("Updated settings"),
                                                    dmc.TableTd(
                                                        dmc.Badge(
                                                            "In progress",
                                                            color="blue",
                                                            variant="light",
                                                            size="sm",
                                                        )
                                                    ),
                                                ]
                                            ),
                                            dmc.TableTr(
                                                [
                                                    dmc.TableTd("Carol"),
                                                    dmc.TableTd("Deleted file"),
                                                    dmc.TableTd(
                                                        dmc.Badge(
                                                            "Failed",
                                                            color="red",
                                                            variant="light",
                                                            size="sm",
                                                        )
                                                    ),
                                                ]
                                            ),
                                            dmc.TableTr(
                                                [
                                                    dmc.TableTd("Dave"),
                                                    dmc.TableTd("Uploaded report"),
                                                    dmc.TableTd(
                                                        dmc.Badge(
                                                            "Complete",
                                                            color="green",
                                                            variant="light",
                                                            size="sm",
                                                        )
                                                    ),
                                                ]
                                            ),
                                            dmc.TableTr(
                                                [
                                                    dmc.TableTd("Eve"),
                                                    dmc.TableTd("Reviewed PR"),
                                                    dmc.TableTd(
                                                        dmc.Badge(
                                                            "Pending",
                                                            color="yellow",
                                                            variant="light",
                                                            size="sm",
                                                        )
                                                    ),
                                                ]
                                            ),
                                        ]
                                    ),
                                ],
                                id="tour-complex-table",
                            ),
                            dmc.Box(
                                [
                                    dmc.Text("Preferences", fw=500, mb="xs"),
                                    dmc.Stack(
                                        [
                                            dmc.Switch(
                                                label="Email notifications",
                                                checked=True,
                                            ),
                                            dmc.Switch(label="Push notifications"),
                                            dmc.Switch(
                                                label="Weekly digest",
                                                checked=True,
                                            ),
                                        ],
                                        gap="xs",
                                    ),
                                ],
                                id="tour-complex-preferences",
                                p="md",
                                style={
                                    "border": "1px solid var(--mantine-color-default-border)",
                                    "borderRadius": "var(--mantine-radius-default)",
                                },
                            ),
                        ],
                        gap="md",
                    ),
                    h=200,
                    type="always",
                ),
            ],
            withBorder=True,
        ),
        dmc.Button("Start tour", id="start-tour-complex", mt="md"),
        dmc.Tour(
            id="tour-complex",
            active=False,
            step=0,
            closeOnOverlayClick=True,
            steps=[
                {
                    "title": "Welcome to the dashboard",
                    "body": (
                        "Let us show you around! This tour will walk you through "
                        "the main features of your new dashboard."
                    ),
                },
                {
                    "target": "#tour-complex-avatar",
                    "title": "Your profile",
                    "body": (
                        "This is your profile section. Click on your avatar to manage "
                        "account settings, change your role, or sign out."
                    ),
                    "position": "bottom-start",
                },
                {
                    "target": "#tour-complex-search",
                    "title": "Search",
                    "body": (
                        "Use the search bar to quickly find projects, users, reports, "
                        "and settings across the entire application."
                    ),
                    "position": "bottom",
                },
                {
                    "target": "#tour-complex-notifications",
                    "title": "Notifications",
                    "body": (
                        "The notification bell shows real-time alerts. The pulsing "
                        "indicator means you have unread notifications."
                    ),
                    "position": "bottom-end",
                },
                {
                    "target": "#tour-complex-tabs",
                    "title": "Navigation tabs",
                    "body": (
                        "Switch between different sections of your dashboard using "
                        "these tabs. Each tab provides a different view of your data."
                    ),
                    "position": "bottom",
                },
                {
                    "target": "#tour-complex-table",
                    "title": "Activity feed",
                    "body": (
                        "The activity table shows recent actions by your team members. "
                        "Each row displays the user, their action, and the current status. "
                        "This element is inside a scroll area – the tour scrolls it "
                        "into view automatically."
                    ),
                    "position": "top",
                    "spotlightPadding": 16,
                },
                {
                    "target": "#tour-complex-preferences",
                    "title": "Preferences",
                    "body": (
                        "Scroll down to find your notification preferences. Customize "
                        "which alerts you receive and how often. You are all set!"
                    ),
                    "position": "top",
                    "spotlightPadding": 0,
                },
            ],
        ),
    ],
)


@callback(
    Output("tour-complex", "active"),
    Output("tour-complex", "step"),
    Input("start-tour-complex", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n_clicks):
    return True, 0

