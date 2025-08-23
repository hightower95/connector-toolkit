from typing import List, Dict, Optional
from connector_toolkit.standards.config import ConnectorPartAspect


class DefaultSpecification:
    def __init__(self, name: str):
        self._name = name
        self._aspects: List[ConnectorPartAspect] = []

    @property
    def name(self) -> str:
        return self._name

    @property
    def aspects(self) -> List[ConnectorPartAspect]:
        return self._aspects

    @property
    def aspect_names(self) -> List[str]:
        return [aspect.name for aspect in self.aspects]

    def get_aspect_dict(self) -> Dict[str, str]:
        return {aspect.name: None for aspect in self.aspects}

    def generate_part_code(self, **kwargs) -> str:
        raise NotImplementedError("Subclasses must implement this method.")
    

    # Alias Methods
    @classmethod
    def from_alias(cls, alias: str):
        raise NotImplementedError("Subclasses must implement this method.")
    
    def get_alias(self, manufacturer) -> str:
        raise NotImplementedError("Subclasses must implement this method.")

    def list_manufacturers(self) -> List[str]:
        return []
    