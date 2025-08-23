import unittest

class test_imports(unittest.TestCase):
    def test_imports(self):
        try:
            from connector_toolkit.builders.d38999.mapper import D38999Mapper
            from connector_toolkit.builders.d38999.specification import D38999_SPECIFICATION
            from connector_toolkit.builders.d38999.connector import D38999Connector
        except ImportError as e:
            self.fail(f"Import failed: {e}")

class test_mapper_registration(unittest.TestCase):
    def test_mapper_registration(self):
        from connector_toolkit.builders import orm_mappers
        from connector_toolkit.builders.d38999.mapper import D38999Mapper

        self.assertIn(D38999Mapper, orm_mappers.mappers, "D38999Mapper is not registered in orm_mappers")


class test_createFromPart(unittest.TestCase):
    def test_createFromPart(self):
        from connector_toolkit.builders import builders
        from connector_toolkit.database.database_part import DBPart

        d38999_part = DBPart(part_number="12345", text_ens=["D38999","9-36P", "Cadmium Plated", "Receptacle", "Plug"])

        for mapper in orm_mappers.mappers:
            if mapper.can_parse_part(d38999_part):
                print(f"Using mapper: {mapper.__name__}")
                connector = mapper.build_connector(d38999_part)
                print(f"Built connector: {connector}")
                self.assertEqual(connector.part_number, "12345")
                self.assertEqual(connector.series, "D38999")
                self.assertEqual(connector.shell_size, "9-36P")
                self.assertEqual(connector.plating, "Cadmium Plated")