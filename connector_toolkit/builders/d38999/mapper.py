
from connector_toolkit.builders.builder import ConnectorMapper
from connector_toolkit.builders.d38999.specification import D38999_SPECIFICATION
from connector_toolkit.builders.d38999.connector import D38999Connector

# We need this class because the Connector and Specification do not need to know about the database.
# The purpose of the Connector is to hold Connector data, and the Specification provides the rules for that data.
# The Builder is responsible for taking a database part and turning it into a Connector using the Specification
class D38999Mapper(ConnectorMapper):
    CONNECTOR_CLASS = D38999Connector
    SPECIFICATION = D38999_SPECIFICATION

    @staticmethod
    def can_parse_part(part) -> bool:
        # Logic to determine if this builder can parse the part
        for text_en_value in part.text_ens:
            if "D38999" in text_en_value:
                return True
        return False
