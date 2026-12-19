"""Punto de entrada raíz del paquete R-SDD (`python -m rsdd`)."""

from __future__ import annotations

from packs.toolkit.cli.rsdd import get_version, main

__version__ = get_version()
__all__ = ["__version__", "get_version", "main"]
