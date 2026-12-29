import unittest
from health_check import is_healthy
from log_counter import count_levels


class TestProjects(unittest.TestCase):
    def test_http_200_is_healthy(self):
        self.assertTrue(is_healthy(200))

    def test_http_500_is_unhealthy(self):
        self.assertFalse(is_healthy(500))

    def test_log_counts(self):
        lines = ["INFO Started", "ERROR Failed", "INFO Restarted"]
        self.assertEqual(count_levels(lines),
                         {"INFO": 2, "WARNING": 0, "ERROR": 1})

    def test_empty_log(self):
        self.assertEqual(count_levels([]),
                         {"INFO": 0, "WARNING": 0, "ERROR": 0})


if __name__ == "__main__":
    unittest.main()
