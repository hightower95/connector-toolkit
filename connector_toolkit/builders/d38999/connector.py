

from connector_toolkit.builders.d38999.specification import D38999_SPECIFICATION
from connector_toolkit.connector import Connector
from connector_toolkit.builders.config import ConnectorPartAspect, AspectValue

class D38999Connector(Connector):
    """
    Represents a D38999 connector with specific attributes and methods.
    """

    def __init__(self, part_number: str):
        super().__init__(part_number)
        self.specification = D38999_SPECIFICATION
        self.material: AspectValue = None
    
    def get_specification(self):
        return self.specification
    
    def get_part_code(self, minified=False, **kwargs):
    
        return self.specification.generate_part_code(
            material=self.material,
            **kwargs
        )

    def __repr__(self):
        return f"D38999Connector(part_number={self.part_number}, material={self.material})"

    @staticmethod
    def can_parse_part(part) -> bool:
        # Logic to determine if this builder can parse the part
        for text_en_value in part.text_ens:
            if "D38999" in text_en_value:
                return True
        return False