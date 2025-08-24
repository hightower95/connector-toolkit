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

    def test_get_mapper_by_specification(self):
        from connector_toolkit.standards import orm_mappers
        from connector_toolkit.standards.d38999.mapper import D38999Mapper
        from connector_toolkit.standards.d38999.specification import D38999Specification

        mapper = orm_mappers.get_mapper_by_specification(D38999Mapper.SPECIFICATION)
        self.assertIsNotNone(mapper, "Mapper for D38999Specification not found")
        self.assertEqual(mapper, D38999Mapper, "Retrieved mapper does not match D38999Mapper")
        self.assertIsInstance(mapper.SPECIFICATION, D38999Specification, "Mapper's specification is not an instance of D38999Specification")

    def test_get_mapper_by_part(self):
        from connector_toolkit.standards import orm_mappers
        from connector_toolkit.standards.d38999.mapper import D38999Mapper
        from connector_toolkit.database.database_part import DBPart
        from connector_toolkit.standards.d38999.specification import D38999Specification

        part = DBPart(part_number="12345", text_ens=["D38999"])
        mapper = orm_mappers.get_mapper_by_part(part)
        self.assertIsNotNone(mapper, "Mapper for given part not found")
        self.assertEqual(mapper, D38999Mapper, "Retrieved mapper does not match D38999Mapper")
        self.assertIsInstance(mapper.SPECIFICATION, D38999Specification, "Mapper's specification is not an instance of D38999Specification")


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
        connector = D38999Connector()

        for aspect in spec.aspects:
            self.assertTrue(hasattr(connector, aspect.name), f"Connector is missing aspect '{aspect.name}'")

    def test_from_part_code_strict(self):
        from connector_toolkit.standards.d38999.specification import D38999Specification, D38999_SPECIFICATION
        from connector_toolkit.standards.d38999.connector import D38999Connector
        from connector_toolkit.standards.config import AspectValue

        # spec = D38999Specification()
        # print(D38999Specification().parse_part_code("D38999/26WA35SN", strict_mode=False))


        part_code = "D38999/26WG35SN"
        connector = D38999_SPECIFICATION.from_part_code(part_code, strict_mode=True)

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
    def setUp(self):
        from connector_toolkit.standards import orm_mappers
        from connector_toolkit.database.database_part import DBPart
        self.part_a = DBPart(part_number="12345", text_ens=["D38999","G","35","Socket" ,"N", "Cadmium Plated", "Jam nut receptacle"])
        self.part_b = DBPart(part_number="12346", text_ens=["D38999","G","35","Pin" ,"A", "Electroless Nickel", "wall mount"])
        self.part_c = DBPart(part_number="12347", text_ens=["D38999","G","35","Socket" ,"N", "Electroless Nickel", "Straight plug"])
        self.part_d = DBPart(part_number="12348", text_ens=["D38999","G","35","Less Socket Contacts" ,"A", "Cadmium Plated", "Straight plug"])
        self.part_e = DBPart(part_number="12345", text_ens=["D38999","G","35","Socket" ,"N", "Cadmium Plated", "Straight plug"])

        self.mapper = orm_mappers.get_mapper_by_part(self.part_a)

    def test_createFromPart(self):
        # from connector_toolkit.standards import orm_mappers
        # from connector_toolkit.database.database_part import DBPart
        from connector_toolkit import Connector
        from connector_toolkit.standards.d38999.connector import D38999Connector
        from connector_toolkit.standards.d38999.mapper import D38999Mapper

        d38999_part = self.part_e

        self.assertTrue(self.mapper.can_parse_part(d38999_part))
        self.assertEqual(self.mapper, D38999Mapper)
        connector = self.mapper.build_connector(d38999_part)
        self.assertIsInstance(connector, Connector)
        self.assertIsInstance(connector, D38999Connector)

        self.assertEqual(connector.shell_type, "Straight plug")
        self.assertEqual(connector.material, "Cadmium Plated")
        self.assertEqual(connector.shell_size, "G")
        self.assertEqual(connector.contact_arrangement, "35")
        self.assertEqual(connector.contact_type, "Socket")
        self.assertEqual(connector.keying, "N")

        self.assertEqual("W" in connector.get_part_code(), True)
        pass

    def test_part_code_generation(self):
        
        conn_a = self.mapper.build_connector(self.part_a)
        part_code_a = conn_a.get_part_code()
        self.assertEqual(part_code_a, "D38999/24WG35SN")
        part_code_a_minified = conn_a.get_part_code(minified=True)
        self.assertEqual(part_code_a_minified, "D38999/24_G35SN")

        conn_b = self.mapper.build_connector(self.part_b)
        part_code_b = conn_b.get_part_code()
        self.assertEqual(part_code_b, "D38999/20FG35PA")

        conn_c = self.mapper.build_connector(self.part_c)
        part_code_c = conn_c.get_part_code()
        self.assertEqual(part_code_c, "D38999/26FG35SN")

        conn_d = self.mapper.build_connector(self.part_d)
        part_code_d = conn_d.get_part_code()
        self.assertEqual(part_code_d, "D38999/26WG35BA")

    def test_generate_connector_part_code_in_text_ens(self):
        from connector_toolkit.standards.d38999.mapper import D38999Mapper
        from connector_toolkit.database.database_part import DBPart

        part = DBPart(part_number="12345", text_ens=["D38999","D38999/24WG35SN"])
        connector = self.mapper.build_connector(part)

        self.assertIsNotNone(connector)
        self.assertEqual(connector.get_part_code(), "D38999/24WG35SN")

        connector_a = self.mapper.build_connector(self.part_a)
        self.assertIsNotNone(connector_a)
        self.assertEqual(connector_a, connector)

    def test_generate_connector_part_code_in_text_ens_conflicting_info(self):
        from connector_toolkit.standards.d38999.mapper import D38999Mapper
        from connector_toolkit.database.database_part import DBPart

        part = DBPart(part_number="12345", text_ens=["D38999","D38999/24WG35SN", "Pin"])
        # Right now we silently ignore the conflicting info 
        connector = self.mapper.build_connector(part)

        self.assertIsNotNone(connector)
        self.assertEqual(connector.get_part_code(), "D38999/24WG35SN")

        connector_a = self.mapper.build_connector(self.part_a)
        self.assertIsNotNone(connector_a)
        self.assertEqual(connector_a, connector)

    def test_part_code_generation_minifying(self):
        conn_a = self.mapper.build_connector(self.part_a)

        part_code_a = conn_a.get_part_code()
        self.assertEqual(part_code_a, "D38999/24WG35SN")
        part_code_a_minified = conn_a.get_part_code(minified=True)
        self.assertEqual(part_code_a_minified, "D38999/24_G35SN")
        part_code_a_minified_keying = conn_a.get_part_code(minified=True, minify_keying=True)
        self.assertEqual(part_code_a_minified_keying, "D38999/24_G35S_")

    def test_get_opposite_connector(self):
        pass

class test_amphenol_tvs_alias(unittest.TestCase):
    def test_alias_discovery(self):
        from connector_toolkit.standards.d38999.alias_configs import AmphenolTVS
        from connector_toolkit.standards.d38999.specification import D38999_SPECIFICATION

        self.assertIn(AmphenolTVS.name, D38999_SPECIFICATION.supported_aliases)

        alias = D38999_SPECIFICATION.get_alias(AmphenolTVS.name)
        self.assertIsNotNone(alias)
        self.assertTrue(hasattr(alias, "generate_alias_from_connector"))
        self.assertTrue(hasattr(alias, "generate_connector_from_alias"))

    def test_create_alias(self):
        from connector_toolkit.standards.d38999.alias_configs import AmphenolTVS
        from connector_toolkit.standards.d38999.mapper import D38999Mapper
        from connector_toolkit.database.database_part import DBPart

        part = DBPart(part_number="12345", text_ens=["D38999","G","35","Socket" ,"N", "Cadmium Plated", "Straight plug"])
        mapper = D38999Mapper()
        connector = mapper.build_connector(part)

        alias = AmphenolTVS.generate_alias_from_connector(connector)

        self.assertIsNotNone(alias)
        # self.assertEqual(alias, "DMS-35S-20-6SN")

    def test_connector_from_alias(self):
        from connector_toolkit.standards.d38999.alias_configs import AmphenolTVS
        from connector_toolkit.standards.d38999.mapper import D38999Mapper
        from connector_toolkit.database.database_part import DBPart
        from connector_toolkit.standards.d38999.connector import D38999Connector

        alias = "TVS06RW-21-35SN"
        connector = AmphenolTVS.generate_connector_from_alias(alias)

        self.assertIsNotNone(connector)
        self.assertIsInstance(connector, D38999Connector)
        self.assertEqual(connector.shell_type.name, "Straight plug")
        self.assertEqual(connector.material.name, "Cadmium")
        self.assertEqual(connector.shell_size.name, "G")
        self.assertEqual(connector.contact_arrangement.name, "35")
        self.assertEqual(connector.contact_type.name, "Socket")
        self.assertEqual(connector.keying.name, "N")
