from __future__ import annotations

import unittest
from collections import defaultdict

from app import webapp


class RouteRegistryTests(unittest.TestCase):
    def test_no_duplicate_path_and_method(self) -> None:
        seen: dict[tuple[str, tuple[str, ...]], list[str]] = defaultdict(list)
        for route in webapp.router.routes:
            methods = tuple(sorted(getattr(route, "methods", None) or []))
            seen[(route.path, methods)].append(route.endpoint.__name__)
        duplicates = {key: names for key, names in seen.items() if len(names) > 1}
        self.assertEqual(duplicates, {})
