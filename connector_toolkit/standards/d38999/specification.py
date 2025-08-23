from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
     from connector_toolkit.standards.d38999.connector import D38999Connector


from connector_toolkit.connector import Connector
from connector_toolkit.standards.config import AspectValue
from connector_toolkit.standards.d38999.config import materials, shell_sizes, contact_types, contact_arrangement, keyings, shell_types
from connector_toolkit.standards.default_specification import DefaultSpecification


class D38999Specification(DefaultSpecification):

    def __init__(self):
        super().__init__("D38999")
        self.shell_type = shell_types
        self.material = materials
        self.shell_size = shell_sizes
        self.contact_arrangement = contact_arrangement
        self.contact_type = contact_types
        self.keying = keyings

        self._aspects = [self.shell_type, self.material, self.shell_size, self.contact_arrangement, self.contact_type, self.keying]

    def get_alias(self, manufacturer) -> str:
        if manufacturer == "Amphenol":
            return "D38999"
        return "D38999"

    def generate_part_code(self, connector: D38999Connector) -> str:
        shell_type: AspectValue = connector.shell_type
        material: AspectValue = connector.material
        shell_size: AspectValue = connector.shell_size
        contact_arrangement: AspectValue = connector.contact_arrangement
        contact_type: AspectValue = connector.contact_type
        keying: AspectValue = connector.keying
        if not material:
            raise ValueError("Material is required to generate part code.")

        return f"D38999/{shell_type.code}{material.code}{shell_size.code}{contact_arrangement.code}{contact_type.code}{keying.code}"

    @classmethod
    def from_alias(cls, alias: str):
        if "D38999" in alias:
            return cls()
        return None

    def __str__(self):
        return f"D38999 Specification: {self.material}"

D38999_SPECIFICATION = D38999Specification()