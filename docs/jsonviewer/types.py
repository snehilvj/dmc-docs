import dash_mantine_components as dmc

data = {
    "name": "Dash Mantine Components",
    "version": "3.2.0",
    "stable": True,
    "deprecated": None,
    "dependencies": {
        "mantine": 9,
        "react": 19,
        "dash": 4,
    },
    "features": {
        "dark_mode": True,
        "typescript": True,
        "accessibility": True,
    },
}

component = dmc.JsonViewer(value=data, withTypes=True, withSize=True)
