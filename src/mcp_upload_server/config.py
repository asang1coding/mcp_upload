"""Configuration helpers for the MCP upload server."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

DEFAULT_UPLOAD_DIR = "uploads"
ENV_UPLOAD_DIR = "MCP_UPLOAD_DIR"


@dataclass(slots=True)
class ServerConfig:
	"""Holds runtime configuration for the upload service."""

	upload_root: Path

	@classmethod
	def from_env(cls) -> "ServerConfig":
		"""Build the configuration using environment variables."""

		raw_path = os.getenv(ENV_UPLOAD_DIR, DEFAULT_UPLOAD_DIR)
		upload_root = Path(raw_path).expanduser()
		return cls(upload_root=upload_root)

	@classmethod
	def from_cli(cls, upload_dir: str | None) -> "ServerConfig":
		"""Build configuration from CLI arguments, falling back to env defaults."""

		if upload_dir:
			upload_root = Path(upload_dir).expanduser()
			return cls(upload_root=upload_root)
		return cls.from_env()

	def prepare(self) -> None:
		"""Ensure directories exist and the path is canonicalised."""

		self.upload_root.mkdir(parents=True, exist_ok=True)
		self.upload_root = self.upload_root.resolve()
