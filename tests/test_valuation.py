import unittest

class TestValuation(unittest.TestCase):
    def test_multiplier(self):
        self.assertEqual(1.45 * 100, 145)

if __name__ == '__main__':
    unittest.main()
