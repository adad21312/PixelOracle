# test_pixeloracle.py
"""
Tests for PixelOracle module.
"""

import unittest
from pixeloracle import PixelOracle

class TestPixelOracle(unittest.TestCase):
    """Test cases for PixelOracle class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PixelOracle()
        self.assertIsInstance(instance, PixelOracle)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PixelOracle()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
