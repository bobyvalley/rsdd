#!/usr/bin/env python3
"""Tests de integración local para packs/studio/server.py (solo stdlib)."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from contextlib import redirect_stdout
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent
REPO_ROOT = STUDIO_DIR.parents[1]
CLI_DIR = REPO_ROOT / "packs" / "toolkit" / "cli"

for extra in (STUDIO_DIR, CLI_DIR):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

import rsdd  # noqa: E402
import server  # noqa: E402


class StudioServerTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        with redirect_stdout(io.StringIO()):
            rsdd.main(["init", "--target", str(self.root), "--profile", "standard"])
        self.spec_dir = self.root / "spec"
        (self.spec_dir / "specs" / "auth").mkdir(parents=True, exist_ok=True)
        (self.spec_dir / "specs" / "auth" / "spec.md").write_text(
            "# SPEC VIVA — Auth\n\nÚltima sincronización: 2026-11-27 (cambio 001-init)\n\n"
            "### [AUTH-R01] Login\n- Escenario: ok\n  - Given u\n  - When w\n  - Then t\n",
            encoding="utf-8",
        )
        (self.spec_dir / "archive" / "001-demo").mkdir(parents=True, exist_ok=True)
        (self.spec_dir / "archive" / "001-demo" / "log.md").write_text(
            "# LOG\nEstado final del cambio: MERGED\n", encoding="utf-8"
        )

        self.httpd = server.create_server(self.spec_dir, self.root, host="127.0.0.1", port=0)
        self.port = self.httpd.server_address[1]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)
        self._tmp.cleanup()

    def _req(self, path: str, method: str = "GET", body: dict | None = None) -> tuple[int, bytes]:
        url = f"http://127.0.0.1:{self.port}{path}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"} if body is not None else {}
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as err:
            return err.code, err.read()

    def test_static_index_and_status_endpoint(self) -> None:
        code, html = self._req("/")
        self.assertEqual(code, 200)
        self.assertIn(b"R-SDD Studio", html)

        code, raw = self._req("/api/status")
        self.assertEqual(code, 200)
        data = json.loads(raw.decode("utf-8"))
        self.assertEqual(data["errors"], [])
        self.assertEqual(data["specs"], ["auth"])

    def test_classify_endpoint_and_override(self) -> None:
        code, raw = self._req("/api/classify", "POST", {"a": 0, "b": 2, "c": 0, "d": 0, "e": 0})
        self.assertEqual(code, 200)
        data = json.loads(raw.decode("utf-8"))
        self.assertEqual(data["level"], 2)
        self.assertTrue(data["override"])

        bad_code, _ = self._req("/api/classify", "POST", {"a": 3, "b": 0, "c": 0, "d": 0, "e": 0})
        self.assertEqual(bad_code, 400)

    def test_path_traversal_and_archive_write_blocked(self) -> None:
        code, _ = self._req("/api/file?path=../README.md")
        self.assertEqual(code, 403)

        code_put, _ = self._req(
            "/api/file",
            "PUT",
            {"path": "archive/001-demo/log.md", "content": "alterado"},
        )
        self.assertEqual(code_put, 403)
        self.assertIn(
            "MERGED",
            (self.spec_dir / "archive" / "001-demo" / "log.md").read_text(encoding="utf-8"),
        )

    def test_read_and_write_spec_file(self) -> None:
        code, _ = self._req(
            "/api/file",
            "PUT",
            {"path": "STATE.md", "content": "# STATE\n\nÚltima actualización: 2026-11-27\n"},
        )
        self.assertEqual(code, 200)

        code_get, raw = self._req("/api/file?path=STATE.md")
        self.assertEqual(code_get, 200)
        payload = json.loads(raw.decode("utf-8"))
        self.assertFalse(payload["readonly"])
        self.assertIn("2026-11-27", payload["content"])

    def test_create_change_via_api_and_close_check(self) -> None:
        code, raw = self._req(
            "/api/changes",
            "POST",
            {
                "slug": "alta-cliente",
                "title": "Alta de cliente",
                "domains": "auth",
                "why": "Permitir registro",
                "what": ["Nuevo endpoint"],
                "out_of_scope": "OAuth",
                "a": 1,
                "b": 1,
                "c": 1,
                "d": 1,
                "e": 1,
                "scenarios": [
                    {
                        "req": "AUTH-R02",
                        "name": "alta",
                        "given": "datos válidos",
                        "when": "envía formulario",
                        "then": "cuenta creada",
                    }
                ],
            },
        )
        self.assertEqual(code, 201)
        created = json.loads(raw.decode("utf-8"))
        self.assertEqual(created["level"], 2)
        change_id = created["change_id"]
        self.assertTrue((self.spec_dir / "changes" / change_id / "proposal.md").is_file())
        self.assertTrue((self.spec_dir / "changes" / change_id / "evidence.md").is_file())

        cc_code, cc_raw = self._req("/api/close-check", "POST", {"change_id": change_id})
        self.assertEqual(cc_code, 200)
        cc = json.loads(cc_raw.decode("utf-8"))
        self.assertFalse(cc["ready"])


if __name__ == "__main__":
    unittest.main()
