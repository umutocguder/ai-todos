# Created by 11Hopem
# Copyright (c) 2026 11Hopem. All rights reserved.
# Licensed under 11Hopem Proprietary License.

import unittest
from pathlib import Path
import sys

# Ensure src is importable
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.todo_parser import TodoParser


class TestTodoParser(unittest.TestCase):
    def setUp(self):
        self.todos_path = PROJECT_ROOT / "TODOS.md"
        self.parser = TodoParser(self.todos_path)

    def test_file_exists(self):
        """Ensure TODOS.md exists and is readable."""
        self.assertTrue(self.todos_path.exists())
        content = self.parser.read_raw_content()
        self.assertGreater(len(content), 500)

    def test_sections_extracted(self):
        """Verify key categories are detected from content."""
        sections = self.parser.extract_sections()
        self.assertIn("finance_accounting", sections)
        self.assertIn("automation_tasks", sections)
        self.assertIn("daily_routines", sections)
        self.assertIn("weekly_routines", sections)
        self.assertIn("monthly_routines", sections)
        self.assertIn("yearly_goals", sections)
        self.assertIn("one_off_tasks", sections)

    def test_statistics(self):
        """Verify summary stats calculates positive numbers."""
        stats = self.parser.get_summary_statistics()
        self.assertGreater(stats["finance_accounting"], 0)
        self.assertGreater(stats["daily_routines"], 0)
        self.assertGreater(sum(stats.values()), 50)


if __name__ == "__main__":
    unittest.main()
