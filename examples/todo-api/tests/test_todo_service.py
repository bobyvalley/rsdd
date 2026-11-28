#!/usr/bin/env python3
"""Tests unitarios reales para examples/todo-api/src/todo_service.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from todo_service import TodoService  # noqa: E402


class TodoServiceTests(unittest.TestCase):
    def test_create_valid_todo_assigns_id_and_pending_state(self) -> None:
        svc = TodoService()
        item = svc.create("  Escribir spec viva  ")
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Escribir spec viva")
        self.assertFalse(item.completed)

    def test_create_rejects_empty_or_too_long_title(self) -> None:
        svc = TodoService()
        with self.assertRaises(ValueError):
            svc.create("   ")
        with self.assertRaises(ValueError):
            svc.create("x" * 101)

    def test_complete_marks_todo_done_and_rejects_unknown_id(self) -> None:
        svc = TodoService()
        item = svc.create("Revisar PR")
        done = svc.complete(item.id)
        self.assertTrue(done.completed)
        with self.assertRaises(KeyError):
            svc.complete(999)

    def test_list_todos_filters_by_completed_status(self) -> None:
        svc = TodoService()
        t1 = svc.create("Primera")
        t2 = svc.create("Segunda")
        svc.complete(t1.id)
        self.assertEqual([t.id for t in svc.list_todos()], [t1.id, t2.id])
        self.assertEqual([t.id for t in svc.list_todos(completed=True)], [t1.id])
        self.assertEqual([t.id for t in svc.list_todos(completed=False)], [t2.id])

    def test_delete_removes_todo_and_rejects_unknown_id(self) -> None:
        svc = TodoService()
        item = svc.create("Temporal")
        svc.delete(item.id)
        self.assertEqual(svc.list_todos(), [])
        with self.assertRaises(KeyError):
            svc.delete(item.id)

    def test_create_performance_under_threshold(self) -> None:
        import time

        svc = TodoService()
        start = time.perf_counter()
        for i in range(100):
            svc.create(f"Tarea {i}")
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        self.assertLess(elapsed_ms, 500.0)


if __name__ == "__main__":
    unittest.main()
