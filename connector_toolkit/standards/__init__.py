
from connector_toolkit.standards.d38999.mapper import D38999Mapper
from connector_toolkit.standards.orm import ConnectorMapper
from connector_toolkit.standards.config import ConnectorPartAspect, AspectValue
from typing import Optional

def _assert_lowercase_config(aspect: ConnectorPartAspect):
    for value in aspect.values:
        assert value.name == value.name.lower(), f"AspectValue name '{value.name}' is not lowercase"
        for alt_name in value.alternative_names:
            assert alt_name == alt_name.lower(), f"AspectValue alternative name '{alt_name}' is not lowercase"

def assert_config_not_conflicted(mapper: ConnectorMapper):
    conflicts_found = []
     # Check for conflicts in aspect values
    spec = mapper.SPECIFICATION
    all_values = {}
    for aspect in spec.aspects:
        for value in aspect.values:
            if value.name in all_values:
                conflicts_found.append(f"Conflict, config in specification {spec.__name__} : Name '{value.name}' appears in multiple aspects.")
            all_values[value.name] = aspect.name

            for alt_name in value.alternative_names:
                if alt_name in all_values:
                    conflicts_found.append(f"Conflict, config in specification {spec.__name__} : Name '{alt_name}' appears in multiple aspects.")
                all_values[alt_name] = aspect.name

    if len(conflicts_found) > 0:
        raise ValueError("Configuration conflicts found:\n" + "\n".join(conflicts_found))

class ORM_Mappers:
    def __init__(self):
        self.mappers = []

    def register_mapper(self, mapper: ConnectorMapper):
        # for aspect in mapper.SPECIFICATION.aspects:
        #     _assert_lowercase_config(aspect)
        assert_config_not_conflicted(mapper)

        self.mappers.append(mapper)

    def get_mapper_by_specification(self, specification) -> Optional[ConnectorMapper]:
        for mapper in self.mappers:
            if mapper.SPECIFICATION == specification:
                return mapper
        return None

    def get_mapper_by_part(self, part) -> Optional[ConnectorMapper]:
        for mapper in self.mappers:
            if mapper.can_parse_part(part):
                return mapper
        return None

orm_mappers = ORM_Mappers()

orm_mappers.register_mapper(D38999Mapper)