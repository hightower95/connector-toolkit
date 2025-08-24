import unittest




class test_ConnectorPartAspect(unittest.TestCase):
    def setUp(self):
        from connector_toolkit.standards.config import ConnectorPartAspect, AspectValue
        self.cadmium = AspectValue(name="Cadmium Plated", alternative_names=["Cadmium"], code="W")
        self.aluminum = AspectValue(name="Aluminum", alternative_names=["Aluminium"], code="A")

        self.aspect = ConnectorPartAspect(
            name="material",
            values=[
                self.cadmium,
                self.aluminum,
            ]
        )

    def test_get_relevant_text_en(self):

        text_ens = ["D38999-XYZ", "Cadmium Plated", "Receptacle"]
        relevant_text, aspect = self.aspect.get_relevant_text_en_and_aspect(text_ens)
        self.assertEqual(relevant_text, "Cadmium Plated")
        self.assertEqual(aspect, self.cadmium)

        text_ens_no_match = ["D38999-XYZ", "Receptacle"]
        relevant_text_no_match, aspect = self.aspect.get_relevant_text_en_and_aspect(text_ens_no_match)
        self.assertIsNone(relevant_text_no_match)
        self.assertIsNone(aspect)

    def test_from_name(self):
        self.assertEqual(self.aspect.from_name("Cadmium"), self.cadmium)
        self.assertEqual(self.aspect.from_name("Cadmium Plated"), self.cadmium)

    def test_from_short_name(self):
        self.assertEqual(self.aspect.get_by_code("A"), self.aluminum)

    def test_name_to_short_name(self):
        self.assertEqual(self.aspect.name_to_short_name("Aluminium"), "A")

    def test_default(self):
        self.assertIsNone(self.aspect.default_value)

    def test_add_aspect_value(self):
        from connector_toolkit.standards.config import AspectValue
        new_value = AspectValue(name="Copper Plated", alternative_names=["Copper"], code="C")
        self.aspect.values.append(new_value)
        self.assertIn(new_value, self.aspect.values)