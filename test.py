"""Tests de les funcions de transformació de text."""

import unittest
import transform


class TestStringMethods(unittest.TestCase):
    """Comprova les transformacions disponibles."""

    def test_is_upper(self):
        """Comprova la conversió a majúscules."""
        string = transform.to_upper_case("hello")
        self.assertEqual(string, "HELLO")

    def test_is_lower(self):
        """Comprova la conversió a minúscules."""
        string = transform.to_lower_case("HELLO")
        self.assertEqual(string, "hello")

    def test_is_capitalize(self):
        """Comprova la capitalització del text."""
        string = transform.to_capitalize("HELLO")
        self.assertEqual(string, "Hello")


if __name__ == '__main__':
    unittest.main()
