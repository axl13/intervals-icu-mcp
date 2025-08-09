# Intervals.icu MCP Server

This project provides a simple MCP server for interacting with the Intervals.icu API.

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/your-username/intervals-icu-server.git
    cd intervals-icu-server
    ```

2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage with Gemini CLI

1.  Open your Gemini CLI settings file (`~/.gemini/settings.json`).

2.  Add the following to the `mcpServers` section, replacing `/path/to/intervals-icu-server` with the actual path to the cloned repository:

    ```json
    "intervals_icu": {
        "command": "fastmcp",
        "args": ["run", "/path/to/intervals-icu-server/intervals_server.py:mcp"]
    }
    ```

3.  Save the settings file. You can now use the `intervals_icu` tools in the Gemini CLI.
