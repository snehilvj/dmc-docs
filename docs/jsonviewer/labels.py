import dash_mantine_components as dmc

component = dmc.JsonViewer(
    value={"name": 'Berliner Philharmoniker', "tour": ['Berlin', 'Wien', 'Prag'] },
    defaultExpandDepth=2,
    withSize=True,
    maxDisplayLength=2,
    collapseStringsAfterLength=10,
    # showMoreLabel="Mehr anzeigen",
    # showLessLabel="Weniger anzeigen",
    withCopyButton=True,
    copyLabel="Kopieren",
    copiedLabel="Kopiert",
    #copyAllAriaLabel="JSON kopieren"
)