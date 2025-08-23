from abc import ABC, abstractmethod

from connector_toolkit.connector import Connector
from connector_toolkit.database.database_part import DBPart


class ConnectorMapper(ABC):
    """
    Abstract base class for connector builders.
    """
    CONNECTOR_CLASS: type[Connector]
    SPECIFICATION: type

    @abstractmethod
    def can_parse_part(self, part: DBPart) -> bool:
        """
        Check if the builder can parse the given part.
        """
        return False
    
    @abstractmethod
    def build_connector(self, part: DBPart) -> Connector:
        """
        Build a connector from the given part.
        """
        raise NotImplementedError("Subclasses must implement this method.")

    @classmethod
    def build_connector(cls, part) -> Connector:
        # Logic to build a D38999 connector from the part
        stack = list(part.text_ens)

        connector_dict = cls.SPECIFICATION.get_dict()

        for aspect in cls.SPECIFICATION.aspects:
            relevant_text_en = aspect.get_relevant_text_en(part.text_ens)

            if relevant_text_en:
                connector_dict[aspect.name] = relevant_text_en
                stack.remove(relevant_text_en)
            else:
                print(f"Warning: No relevant text found for aspect {aspect.name} in part {part.part_number}")

        return cls.CONNECTOR_CLASS.from_dict(
            part_number=part.part_number,
            **connector_dict
        )