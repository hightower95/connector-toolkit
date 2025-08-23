
from connector_toolkit.builders.d38999.mapper import D38999Mapper

class ORM_Mappers:
    def __init__(self):
        self.mappers = []

    def register_mapper(self, mapper):
        self.mappers.append(mapper)

orm_mappers = ORM_Mappers()

# orm_mappers.register_connector_type(D38999Mapper)
orm_mappers.register_mapper(D38999Mapper)