from __future__ import annotations
from typing import Optional, List, TYPE_CHECKING

if TYPE_CHECKING:
    from connector_toolkit.connector import Connector

from dataclasses import dataclass, field
from abc import ABC, abstractmethod

@dataclass(frozen=True, kw_only=True)
class AspectValue:
    name: str
    code: str
    alternative_names: Optional[list[str]] = field(default_factory=list)
    extra: Optional[dict] = field(default_factory=dict)
    
    def __eq__(self, value):
        if isinstance(value, AspectValue):
            return self.name == value.name and self.code == value.code
        elif isinstance(value, str):
            test_value = value.strip().lower()
            return self.name.lower() == test_value or self.code.lower() == test_value or test_value in (name.lower() for name in self.alternative_names)
        
    @classmethod
    def default(cls):
        return cls(name="unassigned", code="<?>")

@dataclass(frozen=True)
class ConnectorPartAspect:
    name: str
    values: list[AspectValue]
    alternative_names: Optional[list[str]] = field(default_factory=list)
    default_value: Optional[AspectValue] = None

    def get_relevant_text_en_and_aspect(self, text_ens: list[str]) -> Optional[tuple[str, AspectValue]]:
        # print(f"Getting relevant text for aspect '{self.name}', checking texts: {text_ens}")

        for text_en in text_ens:
            # Check if the aspect name is in the text_en
            
            for value in self.values:
                if value.name.lower() == text_en.lower():
                    return text_en, value
                for alt_name in value.alternative_names:
                    if alt_name.lower() == text_en.lower():
                        return text_en, value

        return None, None

    def get_by_code(self, code: str, strict_mode: bool = True) -> Optional[AspectValue]:
        for value in self.values:
            if value.code == code:
                return value
    
        if not strict_mode:
            return AspectValue(name="unassigned", code=code)

        return None
    
    def from_name(self, name: str) -> Optional[AspectValue]:
        for value in self.values:
            if value.name == name:
                return value
            for alt_name in value.alternative_names:
                if alt_name == name:
                    return value
        return None
    
    def name_to_short_name(self, name: str) -> Optional[str]:
        value = self.from_name(name)
        if value:
            return value.code
        return None
    
    def get_alternatives(self, name: str) -> List[str]:
        value = self.from_name(name)
        if value:
            return value.alternative_names
        return []
    
    def contains(self, name: str) -> bool:
        return self.get_by_code(name) is not None
    


class AliasConfig(ABC):
    name: str

    @abstractmethod
    def generate_alias_from_connector(self, connector) -> Optional[str]:
        pass

    @abstractmethod
    def generate_connector_from_alias(self, alias: str) -> Connector:
        pass


# Example of a ConnectorPartAspect for materials
# Materials = ConnectorPartAspect(
#     name="Materials",
#     values=[
#         AspectValue(name="Cadmium Plated", alternative_names=["Cadmium"], short_name="W")
#     ]
# )