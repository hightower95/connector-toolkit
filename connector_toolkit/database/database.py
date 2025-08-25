from typing import List
from dataclasses import dataclass
from connector_toolkit.database.database_part import DBPart

__DB_VERSION__ = "0.1"

def get_db_info(part: DBPart) -> dict:
    return part
class ConnectorDatabase:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
        # how old is the db? 1 month? warning... what is the limit?

    def load_parts(self, part_list: List[DBPart]) -> None:
        from connector_toolkit.standards import orm_mappers

        print(orm_mappers)

        for mapper in orm_mappers:
            if mapper.can_parse_part(part_list[0]):
                print(f"Using mapper: {mapper.__name__}")
                for part in part_list:
                    connector = mapper.build_connector(part)
                    db_info = get_db_info(part)
                    connector.db_info = db_info

                    if connector is None:
                        print(f"Failed to build connector for part: {part.part_number}")
                        continue    

                    for alias in connector.specification.aliases:
                        print(f"  {alias.name}: {getattr(connector, alias.name.lower(), 'N/A')}")
                    print(f"Built connector: {connector}")
                break

    def get_by_part_number(self, part_number: str):
        pass

    def get_by_alias(self, alias: str):
        pass

    def get_by_part_code(self, part_code: str):
        pass
        