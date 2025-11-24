"""MCP server implementation for handling file uploads."""

from __future__ import annotations

import asyncio
import base64
import binascii
from pathlib import Path
from typing import Literal

from mcp.server.fastmcp import Context, FastMCP

from .config import ServerConfig

Encoding = Literal["base64", "utf-8"]


def _resolve_target(root: Path, filename: str) -> Path:
	# 检查空文件名
	if not filename:
		raise ValueError("filename must not be empty")
	
	# 检查路径中是否包含空部分
	if "//" in filename:
		raise ValueError("filename must not contain empty parts")
	
	candidate = Path(filename)
	if candidate.is_absolute():
		raise ValueError("filename must be a relative path")
	if any(part == ".." for part in candidate.parts):
		raise ValueError("filename must not contain parent directory references")

	target = (root / candidate).resolve()
	if not target.is_relative_to(root):
		raise ValueError("resolved path escapes the upload root")
	target.parent.mkdir(parents=True, exist_ok=True)
	return target


def create_server(config: ServerConfig) -> FastMCP:
	"""Create and configure the MCP server instance."""

	app = FastMCP("mcp-upload-server")
	root = config.upload_root.resolve(strict=False)

	@app.tool()
	async def upload_file(
		ctx: Context,
		filename: str,
		content: str,
		encoding: Encoding = "base64",
		overwrite: bool = False,
	) -> str:
		"""Persist the provided content to a file."""

		_ = ctx  # FastMCP supplies context, unused in current implementation.
		target_path = _resolve_target(root, filename)
		if target_path.exists() and not overwrite:
			raise ValueError(f"file already exists: {target_path}")

		if encoding == "base64":
			try:
				data = base64.b64decode(content, validate=True)
			except binascii.Error as exc:  # pragma: no cover - defensive programming
				raise ValueError("invalid base64 payload") from exc
		else:
			data = content.encode("utf-8")

		await asyncio.to_thread(target_path.write_bytes, data)
		return str(target_path)

	return app


__all__ = ["create_server"]
