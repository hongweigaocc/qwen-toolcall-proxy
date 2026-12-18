import unittest

from qwen_tool_proxy import Handler, QWEN_STOPS, UPSTREAM_DEFAULT


class ProxyTests(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(UPSTREAM_DEFAULT, 'http://127.0.0.1:8080')
        self.assertIn('<|im_end|>', QWEN_STOPS)

    def test_handler_defaults(self):
        self.assertEqual(Handler.UPSTREAM, UPSTREAM_DEFAULT)
        self.assertGreaterEqual(Handler.MAX_TOOLS, 1)


if __name__ == '__main__':
    unittest.main()
