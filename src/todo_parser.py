# Created by 11Hopem
# Copyright (c) 2026 11Hopem. All rights reserved.
# Licensed under 11Hopem Proprietary License.

import re
from pathlib import Path
from typing import Dict, List


class TodoParser:
    """Parses and structures Apple Notes todo items into distinct actionable categories."""

    def __init__(self, todos_file_path: Path):
        self.todos_file_path = todos_file_path

    def read_raw_content(self) -> str:
        """Reads raw todos content."""
        if not self.todos_file_path.exists():
            raise FileNotFoundError(f"Todo file not found: {self.todos_file_path}")
        return self.todos_file_path.read_text(encoding="utf-8")

    def extract_sections(self) -> Dict[str, List[str]]:
        """Extracts high-level logical sections from the raw markdown file."""
        content = self.read_raw_content()
        lines = [line.strip() for line in content.splitlines()]

        categories: Dict[str, List[str]] = {
            "finance_accounting": [],
            "automation_tasks": [],
            "daily_routines": [],
            "weekly_routines": [],
            "monthly_routines": [],
            "yearly_goals": [],
            "one_off_tasks": [],
            "general_notes": [],
        }

        current_category = "general_notes"

        for line in lines:
            if not line:
                continue

            lower = line.lower()
            if "teyzem hesap" in lower or "banka hareketler" in lower or "borcu neydi" in lower:
                current_category = "finance_accounting"
            elif "fatura ödemek için" in lower or "kampanya için" in lower or "otomatik ödeme" in lower:
                current_category = "automation_tasks"
            elif "günlük rutinler" in lower or "duş:" in lower or "ağırlık:" in lower or "ai ask" in lower:
                current_category = "daily_routines"
            elif "haftalık rutinler" in lower:
                current_category = "weekly_routines"
            elif "aylık rutinler" in lower:
                current_category = "monthly_routines"
            elif "yıllık rutinler" in lower or "yearly" in lower:
                current_category = "yearly_goals"
            elif "tek seferlik todolarım" in lower:
                current_category = "one_off_tasks"

            categories[current_category].append(line)

        return categories

    def get_summary_statistics(self) -> Dict[str, int]:
        """Returns item counts across all identified categories."""
        sections = self.extract_sections()
        return {cat: len(items) for cat, items in sections.items()}
