import dash_mantine_components as dmc


data = {
  "title": "Short title",
  "description": "This is a very long description that will be collapsed because it exceeds the configured character limit for string display in the JSON viewer component.",
  "content": "Another long string value that demonstrates how the collapseStringsAfterLength prop works with different string lengths in the viewer.",
  "short": "ok"
}

component = dmc.JsonViewer(value=data, collapseStringsAfterLength=30)
