"""Environment-based runtime settings."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Runtime settings read from environment variables."""

    tiingo_api_key: str | None = None
    databricks_catalog: str = "workspace"
    databricks_schema: str = "stock_analysis"

    @classmethod
    def from_env(cls, load_dotenv_file: bool = True) -> Settings:
        if load_dotenv_file:
            load_dotenv()
        return cls(
            tiingo_api_key=os.getenv("TIINGO_API_KEY"),
            databricks_catalog=os.getenv("DATABRICKS_CATALOG") or "workspace",
            databricks_schema=os.getenv("DATABRICKS_SCHEMA") or "stock_analysis",
        )

    def require_tiingo_api_key(self) -> str:
        if not self.tiingo_api_key or not self.tiingo_api_key.strip():
            raise ValueError("TIINGO_API_KEY is not set; copy .env.example to .env and set it.")
        return self.tiingo_api_key.strip()
