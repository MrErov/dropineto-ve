"""Carga de configuración fiscal."""

from pathlib import Path

from dropineto.domain.fiscal import FiscalConfig


def load_fiscal_config(path: str | Path) -> FiscalConfig:
    return FiscalConfig.model_validate_json(Path(path).read_text(encoding="utf-8"))
