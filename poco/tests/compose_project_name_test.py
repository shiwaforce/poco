import unittest

from poco.services.command_runners import normalize_compose_project_name


class NormalizeComposeProjectNameTest(unittest.TestCase):

    def test_dot_in_name_becomes_hyphen(self):
        self.assertEqual(normalize_compose_project_name("blabla.bla"), "blabla-bla")

    def test_uppercase_is_lowercased(self):
        self.assertEqual(normalize_compose_project_name("MyProject"), "myproject")

    def test_valid_name_is_unchanged(self):
        self.assertEqual(normalize_compose_project_name("my-project_1"), "my-project_1")

    def test_leading_invalid_characters_are_dropped(self):
        self.assertEqual(normalize_compose_project_name(".hidden"), "hidden")
        self.assertEqual(normalize_compose_project_name("-project"), "project")

    def test_name_without_valid_characters_falls_back(self):
        self.assertEqual(normalize_compose_project_name("..."), "poco")


if __name__ == "__main__":
    unittest.main()
