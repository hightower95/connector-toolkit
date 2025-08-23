from connector_toolkit.standards.config import AspectValue, ConnectorPartAspect

# Follows standard as found on website: 

shell_types = ConnectorPartAspect(
    name="shell_type",
    values=[
        AspectValue(name="Square flange receptacle (Wall mount)", code="20", alternative_names=["wall mount"], extra={"is_receptacle": True}),
        AspectValue(name="Jam nut receptacle", code="24", alternative_names=["jam nut"], extra={"is_receptacle": True}),
        AspectValue(name="Straight plug", code="26", alternative_names=["straight plug","plug"], extra={"is_plug": True}),
    ]
)

materials = ConnectorPartAspect(
    name="material",
    values=[
        AspectValue(name="Electroless Nickel", code="F", alternative_names=["Aluminium"], extra={"plating":"Aluminium"}),
        AspectValue(name="Cadmium", code="W", alternative_names=["Cadmium Plated"], extra={"plating":"Composite"}),
        AspectValue(name="Black Zinc Nickel", code="ZN", alternative_names=["Black Zinc Nickel Plated"], extra={"plating":"Aluminium"}),
    ],
    alternative_names=["plating"]
)

# shell size + contact arrangement, or just insert arrangement?
shell_sizes = ConnectorPartAspect(
    name="shell_size",
    values=[
        AspectValue(name="G", code="G", alternative_names=["9"]),
    ]
)

contact_arrangement = ConnectorPartAspect(
    name="contact_arrangement",
    values=[
        AspectValue(name="35", code="35"),
    ]
)

contact_types = ConnectorPartAspect(
    name="contact_type",
    values=[
        AspectValue(name="Pin", code="P", alternative_names=["pin"]),
        AspectValue(name="Socket", code="S", alternative_names=["socket"]),
        AspectValue(name="Less Pin Contacts", code="A", alternative_names=["less pin contacts"], extra={"warning": "No electrical connection"}),
        AspectValue(name="Less Socket Contacts", code="B", alternative_names=["less socket contacts"], extra={"warning": "No electrical connection"}),
    ],
    alternative_names=["gender"]
)

keyings = ConnectorPartAspect(
    name="keying",
    values=[
        AspectValue(name="A", code="A"),
        AspectValue(name="N", code="N")
    ]
)