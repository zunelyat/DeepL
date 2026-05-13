# test_deeplxtranslate.py
"""
Tests for DeepLXTranslate module.
"""

import unittest
from deeplxtranslate import DeepLXTranslate

class TestDeepLXTranslate(unittest.TestCase):
    """Test cases for DeepLXTranslate class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DeepLXTranslate()
        self.assertIsInstance(instance, DeepLXTranslate)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DeepLXTranslate()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
