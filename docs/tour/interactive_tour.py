import re
from dash import Input, Output, callback
import dash_mantine_components as dmc


SAMPLE_TEXT = """[2026-12-28 13:15:02] WARN: High latency on 192.168.1.45 for @alex_dev.
[2026-12-28 13:15:09] ERROR: Timeout on 10.0.0.12 (retry 3/3) by @alex_dev.
[2026-12-28 13:16:40] INFO: Session started for @priya_ops from 172.16.0.8."""


component = dmc.Container(
    size="md",
    py="xl",
    children=dmc.Stack(
        gap="md",
        children=[
            dmc.Group(
                justify="space-between",
                children=[
                    dmc.Title("Smart Log Inspector", order=3),
                    dmc.Group(
                        gap="xs",
                        children=[
                            dmc.Text("Matches:", size="sm", c="dimmed"),
                            dmc.RollingNumber(
                                id="tour-interactive-match-count",
                                value=0,
                                fw=700,
                            ),
                            dmc.Button(
                                "Take a tour",
                                id="tour-interactive-start",
                                size="xs",
                                variant="light",
                            ),
                        ],
                    ),
                ],
            ),

            dmc.Textarea(
                id="tour-interactive-log-input",
                label="Raw Logs (paste or edit below)",
                value=SAMPLE_TEXT,
                autosize=True,
                minRows=3,
                maxRows=6,
                ff="monospace",
            ),

            dmc.Group(
                justify="space-between",
                children=[
                    dmc.TextInput(
                        id="tour-interactive-search-input",
                        placeholder="Filter custom term...",
                        w=260,
                    ),
                    dmc.ChipGroup(
                        id="tour-interactive-category-chips",
                        multiple=True,
                        value=["severity", "ips", "users"],
                        children=dmc.Group(
                            id="tour-interactive-chips",
                            gap="xs",
                            children=[
                                dmc.Chip(
                                    "Severity",
                                    value="severity",
                                    color="red",
                                ),
                                dmc.Chip(
                                    "IPs",
                                    value="ips",
                                    color="cyan",
                                ),
                                dmc.Chip(
                                    "Users",
                                    value="users",
                                    color="grape",
                                ),
                            ],
                        ),
                    ),
                ],
            ),

            dmc.Paper(
                withBorder=True,
                p="md",
                radius="md",
                children=dmc.Scroller(
                    h=180,
                    children=dmc.Highlight(
                        id="tour-interactive-log-display",
                        children=SAMPLE_TEXT,
                        highlight=[],
                        ff="monospace",
                        fz="sm",
                        style={"whiteSpace": "pre-wrap"},
                        highlightStyles={
                            "borderRadius": 4,
                            "paddingInline": 4,
                            "fontWeight": 600,
                        },
                    ),
                ),
            ),

            dmc.Tour(
                id="tour-interactive",
                active=False,
                step=0,
                closeOnOverlayClick=False,
                withOverlayInteraction=True,
                steps=[
                    {
                        "title": "Welcome to Smart Log Inspector",
                        "body": (
                            "This app helps you inspect log files by "
                            "highlighting important information such as "
                            "severity levels, IP addresses, and usernames. "
                            "Let's take a quick tour."
                        ),
                    },
                    {
                        "target": "#tour-interactive-log-input",
                        "title": "1. Add your logs",
                        "body": (
                            "Paste your log text here, or edit the sample "
                            "text. The results update automatically as "
                            "you make changes."
                        ),
                    },
                    {
                        "target": "#tour-interactive-chips",
                        "title": "2. Choose what to highlight",
                        "body": (
                            "Use the filters below to highlight different "
                            "types of information. You can select any "
                            "combination of Severity, IPs, and Users. "
                            "Click a selected chip to turn that filter off."
                        ),
                        "position": "top",
                    },
                    {
                        "target": "#tour-interactive-search-input",
                        "title": "3. Search for a custom term",
                        "position": "top",
                        "body": dmc.Box(
                            children=[
                                dmc.Text(
                                    "You can also highlight any word or "
                                    "phrase in the logs."
                                ),
                                dmc.Text(
                                    "Click the button to try searching for "
                                    "2026."
                                ),
                                dmc.Button(
                                    "Try 2026",
                                    id="tour-interactive-try-search",
                                    color="yellow",
                                    variant="light",
                                ),
                            ],
                        ),
                    },
                    {
                        "target": "#tour-interactive-search-input",
                        "title": "4. Try your own search",
                        "position": "top",
                        "body": (
                            "The search term is now filled in. Replace "
                            "it with another word or phrase "
                            "to see how the results change."
                        ),
                    },
                    {
                        "target": "#tour-interactive-log-display",
                        "title": "5. Review the results",
                        "body": (
                            "Matching text is highlighted using the "
                            "colors associated with each filter. Custom "
                            "search terms are highlighted in yellow."
                        ),
                    },
                    {
                        "target": "#tour-interactive-match-count",
                        "title": "6. Check the match count",
                        "body": (
                            "This counter shows the total number of "
                            "matches across your selected categories "
                            "and custom search term."
                        ),
                    },
                    {
                        "title": "You're ready to go!",
                        "body": (
                            "Paste your own logs, choose the information "
                            "you want to inspect, and use the custom "
                            "search to find anything else."
                        ),
                    },
                ],
            ),
        ],
    ),
)


@callback(
    Output("tour-interactive-log-display", "children"),
    Output("tour-interactive-log-display", "highlight"),
    Output("tour-interactive-match-count", "value"),
    Input("tour-interactive-log-input", "value"),
    Input("tour-interactive-search-input", "value"),
    Input("tour-interactive-category-chips", "value"),
)
def update_highlights(log_text, query, categories):
    text = log_text or ""
    terms = []
    patterns = {
        "severity": (r"\b(?:ERROR|WARN|INFO)\b", "red"),
        "ips": (r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "cyan"),
        "users": (r"@\w+", "grape"),
    }

    total_matches = 0

    for cat in categories or []:
        regex, color = patterns[cat]
        found = re.findall(regex, text)
        total_matches += len(found)

        for token in set(found):
            terms.append({"text": token, "color": color})

    if query and query.strip():
        clean = query.strip()
        terms.append({"text": clean, "color": "yellow"})
        total_matches += len(re.findall(re.escape(clean), text, re.I))

    return text, terms, total_matches


@callback(
    Output("tour-interactive", "active"),
    Output("tour-interactive", "step"),
    Input("tour-interactive-start", "n_clicks"),
    prevent_initial_call=True,
)
def start_tour(n):
    return True, 0


@callback(
    Output("tour-interactive-search-input", "value"),
    Input("tour-interactive-try-search", "n_clicks"),
    prevent_initial_call=True,
)
def try_search(n):
    return "2026"