import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestQueryRouter(unittest.TestCase):
    def test_imports(self):
        import query_router
        self.assertTrue(hasattr(query_router, 'classify_intent'))
        
        # Test basic keyword fallback logic assuming no OpenAI key is mocked here
        self.assertEqual(query_router.classify_intent("How do I pay my bill?"), "Billing")
        self.assertEqual(query_router.classify_intent("I found a bug in the code."), "Support")

if __name__ == '__main__':
    unittest.main()
