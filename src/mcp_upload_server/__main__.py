"""Command line entry point for the MCP upload server."""

from __future__ import annotations

import argparse
import logging
from typing import Sequence

from .config import ServerConfig
from .server import create_server


def build_arg_parser() -> argparse.ArgumentParser:
	parser = argparse.ArgumentParser(description="Run the MCP upload server")
	parser.add_argument(
		"--upload-dir",
		help="Directory where uploaded files will be stored (defaults to env or ./uploads)",
	)
	parser.add_argument(
		"--log-level",
		default="INFO",
		choices=["CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"],
		help="Logging verbosity",
	)
	return parser


def main(argv: Sequence[str] | None = None) -> int:
	parser = build_arg_parser()
	args = parser.parse_args(argv)

	logging.basicConfig(level=getattr(logging, args.log_level))

	config = ServerConfig.from_cli(args.upload_dir)
	config.prepare()

	server = create_server(config)
	server.run()
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
