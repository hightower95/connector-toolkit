from __future__ import annotations
from typing import TYPE_CHECKING, Optional
if TYPE_CHECKING:
     from connector_toolkit.standards.d38999.connector import D38999Connector
     from connector_toolkit.standards.config import AliasConfig


from connector_toolkit.connector import Connector
from connector_toolkit.standards.config import AspectValue
from connector_toolkit.standards.d38999.config import materials, shell_sizes, contact_types, contact_arrangement, keyings, shell_types
from connector_toolkit.standards.default_specification import DefaultSpecification
import re
from connector_toolkit.standards.d38999.alias_configs import D38999_ALIASES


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

    
    def generate_part_code(self, connector: D38999Connector, minified: bool = False, minify_keying: bool = False, **kwargs) -> str:
        shell_type: AspectValue = connector.shell_type
        material: AspectValue = connector.material
        shell_size: AspectValue = connector.shell_size
        contact_arrangement: AspectValue = connector.contact_arrangement
        contact_type: AspectValue = connector.contact_type
        keying: AspectValue = connector.keying
        if not material:
            raise ValueError("Material is required to generate part code.")
        
        if minify_keying:
            keying_str = "_"
        else:
            keying_str = keying.code
        
        if minified:
            return f"D38999/{shell_type.code}_{shell_size.code}{contact_arrangement.code}{contact_type.code}{keying_str}"
        else:
            return f"D38999/{shell_type.code}{material.code}{shell_size.code}{contact_arrangement.code}{contact_type.code}{keying_str}"

    def from_part_code(self, part_code: str, strict_mode: bool = False) -> Optional[D38999Connector]:
        from connector_toolkit.standards.d38999.connector import D38999Connector
        pattern = r'(?:D38999/)?(\d+)([A-Za-z]+)([A-Za-z])(\d+)([A-Za-z])([A-Za-z])'
        match = re.match(pattern, part_code)
        if not match:
            return None

        shell_type_match = match.group(1)
        material_match = match.group(2)
        shell_size_match = match.group(3)
        contact_arrangement_match = match.group(4)
        contact_type_match = match.group(5)
        keying_match = match.group(6)
    
        if strict_mode:
            shell_type_in_config = shell_types.contains(shell_type_match)
            material_in_config = materials.contains(material_match)
            shell_size_in_config = shell_sizes.contains(shell_size_match)
            contact_arrangement_in_config = contact_arrangement.contains(contact_arrangement_match)
            contact_type_in_config = contact_types.contains(contact_type_match)
            keying_in_config = keyings.contains(keying_match)

            standard_connector = \
                shell_type_in_config and \
                material_in_config and \
                shell_size_in_config and \
                contact_arrangement_in_config and \
                contact_type_in_config and \
                keying_in_config

            if not standard_connector:
                return None
            
        return D38999Connector.from_parts(
            shell_type=shell_types.get_by_code(shell_type_match, strict_mode=strict_mode),
            material=materials.get_by_code(material_match, strict_mode=strict_mode),
            shell_size=shell_sizes.get_by_code(shell_size_match, strict_mode=strict_mode),
            contact_arrangement=contact_arrangement.get_by_code(contact_arrangement_match, strict_mode=strict_mode),
            contact_type=contact_types.get_by_code(contact_type_match, strict_mode=strict_mode),
            keying=keyings.get_by_code(keying_match, strict_mode=strict_mode)
        )
    
    def from_aspect_codes(self, **codes) -> Optional[D38999Connector]:
        from connector_toolkit.standards.d38999.connector import D38999Connector
        return D38999Connector.from_parts(
            shell_type=shell_types.get_by_code(codes.get("shell_type", ""), strict_mode=True),
            material=materials.get_by_code(codes.get("material", ""), strict_mode=True),
            shell_size=shell_sizes.get_by_code(codes.get("shell_size", ""), strict_mode=True),
            contact_arrangement=contact_arrangement.get_by_code(codes.get("contact_arrangement", ""), strict_mode=True),
            contact_type=contact_types.get_by_code(codes.get("contact_type", ""), strict_mode=True),
            keying=keyings.get_by_code(codes.get("keying", ""), strict_mode=True)
        )

    @property
    def supported_aliases(self) -> list[str]:
        return [alias.name for alias in D38999_ALIASES]

    def from_alias(self, alias: str) -> Optional[D38999Connector]:
        for alias in D38999_ALIASES:
            connector = alias.generate_connector_from_alias(alias)
            if connector:
                return connector
        
        return None

    def get_alias(self, manufacturer: str) -> Optional[AliasConfig]:
        alias_to_use = None
        for alias in D38999_ALIASES:
            if alias.name == manufacturer:
                return alias
        
        return None
    
    

    def __str__(self):
        return f"D38999 Specification: {self.material}"

D38999_SPECIFICATION = D38999Specification()