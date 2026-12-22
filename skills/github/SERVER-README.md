# Keddeh Systems | Engineering MCP service

Official instructions: https://developers.openai.com/plugins/build/mcp-server ; https://developers.openai.com/plugins/build/auth ; https://developers.openai.com/plugins/deploy/connect-chatgpt

Python 3.11+, create a virtual environment, install `pip install -r requirements.txt`, run `python scripts/test_task_check.py`, then `python scripts/server.py`. Inspect http://127.0.0.1:8787/mcp using `npx @modelcontextprotocol/inspector@latest`. Test initialization, listing and each tool with valid and invalid inputs. Local read-only service only; do not expose private data or mutations without OAuth 2.1 resource-server validation and owner authorization. Production requires stable HTTPS, or supported private tunnel for testing. Connect via ChatGPT Plugins > Add custom MCP server after inspection. Native execution binding, authentication, live inspection and installation are not implemented by this revision.
