import unittest

class test_valid_standards(unittest.TestCase):
    def test_standards_load(self):
        try:
            from connector_toolkit.standards import orm_mappers

            for mapper in orm_mappers.mappers:
                self.assertIsNotNone(mapper())
                self.assertTrue(hasattr(mapper, "can_parse_part"))
                self.assertTrue(hasattr(mapper, "build_connector"))

        except ImportError as e:
            self.fail(f"Import failed: {e}")

    def test_can_parse_rejects_bad_DBPart(self):
        from connector_toolkit.standards import orm_mappers
        from connector_toolkit.database.database_part import DBPart

        fake_part = DBPart(part_number="00000", text_ens=["NonExistentStandard","XYZ"])
        
        found_mapper = False
        for mapper in orm_mappers.mappers:
            self.assertFalse(mapper.can_parse_part(fake_part), f"Mapper {mapper.__name__} should not parse fake part")

        self.assertFalse(found_mapper, "No mapper could parse the fake part")

