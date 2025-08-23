import unittest



class test_imports(unittest.TestCase):
    def test_imports(self):
        try:
            from connector_toolkit.standards.d38999.mapper import D38999Mapper
            from connector_toolkit.standards.d38999.specification import D38999_SPECIFICATION
            from connector_toolkit.standards.d38999.connector import D38999Connector
        except ImportError as e:
            self.fail(f"Import failed: {e}")

class test_mapper_registration(unittest.TestCase):
    def test_mapper_registration(self):
        from connector_toolkit.standards import orm_mappers
        from connector_toolkit.standards.d38999.mapper import D38999Mapper

        self.assertIn(D38999Mapper, orm_mappers.mappers, "D38999Mapper is not registered in orm_mappers")


class test_specification(unittest.TestCase):
    def test_specification(self):
        from connector_toolkit.standards.d38999.specification import D38999Specification, D38999_SPECIFICATION
        from connector_toolkit.standards.config import ConnectorPartAspect, AspectValue

        spec = D38999Specification()

        expected_aspect_names = ["material", "shell_type", "shell_size", "contact_arrangement", "contact_type", "keying"]

        self.assertIsInstance(spec, D38999Specification)

        for expected_name in expected_aspect_names:
            self.assertIn(expected_name, spec.aspect_names, f"Aspect '{expected_name}' not found in specification.")
        
        for aspect in spec.aspects:
            self.assertIsInstance(aspect, ConnectorPartAspect)
            self.assertIn(aspect.name, spec.aspect_names)

    def test_config_conflicts(self):
        from connector_toolkit.standards.d38999.specification import D38999Specification
        from connector_toolkit.standards.config import ConnectorPartAspect, AspectValue

        spec = D38999Specification()

        # Check for conflicts in aspect values
        all_values = {}
        for aspect in spec.aspects:
            for value in aspect.values:
                if value.name in all_values:
                    self.fail(f"Conflict: Value name '{value.name}' appears in multiple aspects.")
                all_values[value.name] = aspect.name

                for alt_name in value.alternative_names:
                    if alt_name in all_values:
                        self.fail(f"Conflict: Alternative name '{alt_name}' appears in multiple aspects.")
                    all_values[alt_name] = aspect.name

    def test_spec_matches_connector(self):
        from connector_toolkit.standards.d38999.specification import D38999Specification
        from connector_toolkit.standards.d38999.connector import D38999Connector

        spec = D38999Specification()
        connector = D38999Connector(part_number="12345")

        for aspect in spec.aspects:
            self.assertTrue(hasattr(connector, aspect.name), f"Connector is missing aspect '{aspect.name}'")

    def test_from_part_code_strict(self):
        from connector_toolkit.standards.d38999.specification import D38999Specification, D38999_SPECIFICATION
        from connector_toolkit.standards.d38999.connector import D38999Connector
        from connector_toolkit.standards.config import AspectValue

        # spec = D38999Specification()
        # print(D38999Specification().parse_part_code("D38999/26WA35SN", strict_mode=False))


        part_code = "D38999/26WG35SN"
        connector = D38999_SPECIFICATION.parse_part_code(part_code, strict_mode=True)

        # self.assertIsInstance(connector, D38999Connector)
        self.assertIsNotNone(connector, "Failed to parse part code in strict mode.")

        self.assertEqual(connector.shell_type.name, "Straight plug")
        self.assertEqual(connector.material.name, "Cadmium")
        self.assertEqual(connector.shell_size.name, "G")
        self.assertEqual(connector.contact_arrangement.name, "35")
        self.assertEqual(connector.contact_type.name, "Socket")
        self.assertEqual(connector.keying.name, "N")

        self.assertEqual(connector.get_part_code(), part_code)

class test_createFromPart(unittest.TestCase):
    def test_createFromPart(self):
        from connector_toolkit.standards import orm_mappers
        from connector_toolkit.database.database_part import DBPart
        from connector_toolkit import Connector
        from connector_toolkit.standards.d38999.connector import D38999Connector
        from connector_toolkit.standards.d38999.mapper import D38999Mapper

        d38999_part = DBPart(part_number="12345", text_ens=["D38999","G","35","Socket" ,"N", "Cadmium Plated", "Straight plug"])

        for mapper in orm_mappers.mappers:
            if mapper.can_parse_part(d38999_part):
                self.assertEqual(mapper, D38999Mapper)
                connector = mapper.build_connector(d38999_part)
                self.assertIsInstance(connector, Connector)
                self.assertIsInstance(connector, D38999Connector)

                self.assertEqual(connector.part_number, "12345")

                self.assertEqual(connector.shell_type, "Straight plug")
                self.assertEqual(connector.material, "Cadmium Plated")
                self.assertEqual(connector.shell_size, "G")
                self.assertEqual(connector.contact_arrangement, "35")
                self.assertEqual(connector.contact_type, "Socket")
                self.assertEqual(connector.keying, "N")

                self.assertEqual("W" in connector.get_part_code(), True)

    def test_get_opposite_connector(self):
        pass