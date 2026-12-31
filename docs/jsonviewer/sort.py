import dash_mantine_components as dmc

data = {
  "zebra": "last",
  "apple": "first",
  "mango": "middle",
  "banana": "second",
  "nested": {
    "zoo": 3,
    "ark": 1,
    "bee": 2
  }
}

component = dmc.JsonViewer(value=data, sortKeys=True)