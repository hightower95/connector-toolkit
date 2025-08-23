

from connector_toolkit.standards.d38999.specification import D38999_SPECIFICATION
from connector_toolkit.connector import Connector
from connector_toolkit.standards.config import ConnectorPartAspect, AspectValue

class D38999Connector(Connector):
    """
    Represents a D38999 connector with specific attributes and methods.
    """

    def __init__(self, part_number: str):
        super().__init__(part_number)
        self._specification = D38999_SPECIFICATION
        self.shell_type: AspectValue = AspectValue.default()
        self.material: AspectValue = AspectValue.default()
    
    def __repr__(self):
        return f"D38999Connector(part_number={self.part_number}, material={self.material})"

    @staticmethod
    def can_parse_part(part) -> bool:
        # Logic to determine if this builder can parse the part
        for text_en_value in part.text_ens:
            if "D38999" in text_en_value:
                return True
        return False
    
    @classmethod
    def from_part_code(cls, part_code: str, strict_mode: bool = False) -> 'D38999Connector':
        # In strict mode, we expect the aspects within the part code to strictly match the standard values. For specialist applications strict mode
        # will likely rejected these 'exotic' values.
        part_dict = D38999_SPECIFICATION.parse_part_code(part_code, strict_mode) 

        if part_dict:
            return cls(**part_dict)
        return None