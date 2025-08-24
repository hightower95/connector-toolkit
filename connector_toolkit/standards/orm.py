from abc import ABC, abstractmethod

from connector_toolkit.connector import Connector
from connector_toolkit.database.database_part import DBPart
from connector_toolkit.standards.default_specification import DefaultSpecification
from connector_toolkit.standards.config import ConnectorPartAspect
from typing import Optional, Type


class ConnectorMapper(ABC):
    """
    Abstract base class for connector builders.
    """
    CONNECTOR_CLASS: Type[Connector]
    SPECIFICATION: Type[DefaultSpecification]

    @abstractmethod
    def can_parse_part(self, part: DBPart) -> bool:
        """
        Check if the builder can parse the given part.
        """
        return False
    
    @classmethod
    def build_connector(cls, part: DBPart, allow_partial: bool = False) -> Connector:
        # Logic to build a D38999 connector from the part
        stack = list(part.text_ens)
        print(f"Building connector for part {part.part_number} with texts: {stack}")

        # This is a dictionary of all the properties the connector can have, initialized to None
        connector_dict = cls.SPECIFICATION.get_aspect_dict()

        # 1. Maybe we have a part code we can use?, not strict mode because we assume this connector has been used in the wild
        for text_en in part.text_ens:
            connector = cls.SPECIFICATION.from_part_code(text_en, strict_mode=False)
            if connector:
                return connector

        for aspect in cls.SPECIFICATION.aspects:
            aspect: ConnectorPartAspect
            relevant_text_en, relevant_aspect = aspect.get_relevant_text_en_and_aspect(part.text_ens)
            print(f"Aspect: {aspect.name}, Relevant text: {relevant_text_en}")

            if relevant_text_en:
                connector_dict[aspect.name] = relevant_aspect
                stack.remove(relevant_text_en)
            else:
                print(f"Warning: No relevant text found for aspect {aspect.name} in part {part.part_number}")

        # If any values are still None, set them to the default value if it exists
        for aspect in cls.SPECIFICATION.aspects:
            if connector_dict[aspect.name] is None and aspect.default_value is not None:
                connector_dict[aspect.name] = aspect.default_value
        print(f"Final connector dict: {connector_dict}")

        # If any values are still None, raise an error
        if not allow_partial:
            for aspect in cls.SPECIFICATION.aspects:
                if connector_dict[aspect.name] is None:
                    raise ValueError(f"Missing value for aspect {aspect.name} in part {part.part_number}")

        return cls.CONNECTOR_CLASS.from_dict(
            **connector_dict
        )