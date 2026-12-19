"""Permite ejecutar `python -m rsdd ...` desde cualquier entorno Python."""

from __future__ import annotations

import sys

from packs.toolkit.cli.rsdd import main

if __name__ == "__main__":
    sys.exit(main())
