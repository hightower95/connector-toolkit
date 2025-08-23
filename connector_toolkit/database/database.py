from typing import List
from dataclasses import dataclass
from connector_toolkit.database.database_part import DBPart

class ConnectorDatabase:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None

    def load_parts(self, part_list: List[DBPart]) -> None:
        from connector_toolkit.standards import builders

        print(builders)
        
        for builder in builders:
            if builder.can_parse_part(part_list[0]):
                print(f"Using builder: {builder.__name__}")
                for part in part_list:
                    connector = builder.build_connector(part)
                    print(f"Built connector: {connector}")
                break
        