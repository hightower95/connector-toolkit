

from typing import Optional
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
        self.shell_size: AspectValue = AspectValue.default()
        self.contact_arrangement: AspectValue = AspectValue.default()
        self.contact_type: AspectValue = AspectValue.default()
        self.keying: AspectValue = AspectValue.default()
    
    def __repr__(self):
        return f"D38999Connector(part_number={self.part_number}, material={self.material})"
    
    @classmethod
    def from_parts(cls,
                   part_number: str,
                   shell_type: AspectValue,
                   material: AspectValue,
                   shell_size: AspectValue,
                   contact_arrangement: AspectValue,
                   contact_type: AspectValue,
                   keying: AspectValue) -> 'D38999Connector':
        connector = cls(part_number)
        connector.shell_type = shell_type
        connector.material = material
        connector.shell_size = shell_size
        connector.contact_arrangement = contact_arrangement
        connector.contact_type = contact_type
        connector.keying = keying
        return connector

    @classmethod
    def from_part_code(cls, part_code: str, strict_mode: bool = False) -> Optional['D38999Connector']:
        # In strict mode, we expect the aspects within the part code to strictly match the standard values. For specialist applications strict mode
        # will likely rejected these 'exotic' values.
        new_connector = D38999_SPECIFICATION.parse_part_code(part_code, strict_mode)

        return new_connector