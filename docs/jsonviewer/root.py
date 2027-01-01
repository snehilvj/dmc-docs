import dash_mantine_components as dmc

data = {
  "id": 1,
  "name": "Mantine",
  "type": "library"
}

component = dmc.JsonViewer(value=data, rootName="response")
