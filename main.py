
from dataclasses import dataclass
from typing import Optional, Dict, Any, List

from connector_toolkit.database.database_part import DBPart
from connector_toolkit.database.database import ConnectorDatabase
# 1. Load all parts
sample_data = [
    DBPart(part_number="12345", text_ens=["D38999","9-36P", "Cadmium Plated", "Receptacle", "Plug"]),
    DBPart(part_number="12345", text_ens=["D38999","9-36P", "Tin Zinc", "Receptacle", "Socket"]),
    DBPart(part_number="67890", text_ens=["VG95234"]),
]

# 2. Create a ConnectorDatabase instance
connector_db = ConnectorDatabase(db_name="SampleDB")

# 3. Load the parts into the database
# connector_db.load_parts(sample_data)

print("hello world")

d38999_part = DBPart(part_number="12345", text_ens=["D38999","G","35","Socket" ,"N", "Cadmium Plated", "Receptacle", "Straight plug"])


from connector_toolkit.standards import orm_mappers

for mapper in orm_mappers.mappers:
    if mapper.can_parse_part(d38999_part):
        print(f"Using mapper: {mapper.__name__}")
        connector = mapper.build_connector(d38999_part, allow_partial=True )
        print(f"Built connector: {connector}")
        print(connector.material)
        print(connector.material == "Cadmium Plated")
        print(connector.part_code)

        
        break

from connector_toolkit.standards.d38999.specification import D38999Specification
print(D38999Specification().from_part_code("D38999/26WG35SN", strict_mode=False))
print(D38999Specification().from_part_code("D38999/26QG35SN", strict_mode=False))
print(D38999Specification().from_part_code("D38999/26QG35SN", strict_mode=True))

from connector_toolkit.standards.d38999.alias_configs import AmphenolTVS

alias = AmphenolTVS.generate_alias_from_connector(connector)
print(connector, alias)