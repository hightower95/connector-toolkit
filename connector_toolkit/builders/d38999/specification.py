
from connector_toolkit.builders.config import ConnectorPartAspect, AspectValue


d38999_materials = ConnectorPartAspect(
    name="material",
    values=[
        AspectValue(name="Aluminum", short_name="A", alternative_names=["Aluminium"]),
        AspectValue(name="Copper", short_name="C", alternative_names=["Copper"]),
        AspectValue(name="Plastic", short_name="P", alternative_names=["Plastic"]),
        AspectValue(name="Cadmium", short_name="W", alternative_names=["Cadmium Plated"]),
    ]
)

class D38999Specification:
    
    def __init__(self):
        self.material = d38999_materials

    @property
    def aspects(self):
        return [self.material]
    
    def get_dict(self) -> dict[str, str]: 
        to_return = {}
        for aspect in self.aspects:
            to_return[aspect.name] = None

        return to_return
    
    def get_alias(self, manufacturer) -> str:
        if manufacturer == "Amphenol":
            return "D38999"
        return "D38999"
    
    def generate_part_code(self, **kwargs) -> str:
        material: AspectValue = kwargs.get("material")
        if not material:
            raise ValueError("Material is required to generate part code.")
        
        return f"{material.short_name}...{material.name}"
    
    @classmethod
    def from_alias(cls, alias: str):
        if "D38999" in alias:
            return cls()
        return None

    def __str__(self):
        return f"D38999 Specification: {self.material}"

D38999_SPECIFICATION = D38999Specification()