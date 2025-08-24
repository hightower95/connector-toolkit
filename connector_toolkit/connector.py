from __future__ import annotations
from typing import TYPE_CHECKING, Optional
if TYPE_CHECKING:
    from connector_toolkit.standards.default_specification import DefaultSpecification

from abc import ABC, abstractmethod

class Connector(ABC):
    def __init__(self):
        from connector_toolkit.standards.default_specification import DEFAULT_SPECIFICATION
        self._specification: DefaultSpecification = DEFAULT_SPECIFICATION

    def get_part_code(self, minified=False, **kwargs):
        if not self.specification:
            raise ValueError("Specification is not set for this connector.")
        else:
            return self.specification.generate_part_code(self, minified=minified, **kwargs)
    
    @property
    def specification(self) -> DefaultSpecification:
        return self._specification

    @property
    def part_code(self) -> str:
        return self.get_part_code(minified=False)

    @property
    def minified_part_code(self) -> str:
        return self.get_part_code(minified=True)
    
    @property
    def part_family(self) -> str:
        if self.specification:
            return self.specification.name
        return "Unknown"

    @classmethod
    def from_dict(cls, *args, **data):
        instance = cls()
        for key, value in data.items():
            if hasattr(instance, key):
                setattr(instance, key, value)
            else:
                print(f"Warning: Unknown attribute {key} for {cls.__name__}")
                # TODO - log warning
                setattr(instance, key, value)
        return instance
    
    def __eq__(self, other):
        if not isinstance(other, Connector):
            return False
        return self.part_code == other.part_code
    
    def __repr__(self):
        return f"Connector(part family={self.part_family}, part code={self.part_code})"
