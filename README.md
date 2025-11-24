# MCP Upload Server

MCP Upload Server is a Python implementation of a Model Context Protocol (MCP) server that uploads files into a configurable directory and can be registered directly inside VS Code.

## Features

- Exposes an MCP tool `upload_file` that writes content to the configured upload root
- Upload root can be configured via CLI or the `MCP_UPLOAD_DIR` environment variable
- Accepts `base64` binaries or raw `utf-8` text payloads
- Ready for integration with the VS Code Model Context Protocol extension

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -e .
```

## Running the server

```powershell
python -m mcp_upload_server --upload-dir "d:/data/uploads"
```

If `--upload-dir` is omitted the value is read from `MCP_UPLOAD_DIR`, falling back to `./uploads` relative to the working directory.

## VS Code configuration example

Add the following snippet to `.vscode/settings.json` (or your user settings) to register the server:

```json
{
	"modelContextProtocol.servers": {
		"mcp-upload": {
			"command": "mcp-upload-server",
			"args": [],
			"env": {
				"MCP_UPLOAD_DIR": "d:/data/uploads"
			}
		}
	}
}
```

Ensure the path configured in `MCP_UPLOAD_DIR` is writable by the VS Code process.

## MCP tool contract

- `upload_file`
	- `filename`: relative path without `..` segments or absolute prefixes
	- `content`: file payload; Base64 string when `encoding=base64`, otherwise plain text
	- `encoding`: either `base64` (default) or `utf-8`
	- `overwrite`: set to `true` to replace an existing file

On success the tool returns the absolute path of the written file.
