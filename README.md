# fd-server-mcp

MCP server exposing fixed deposit tools for the agentgateway RBAC demo.

## Tools

| Tool | Type | Description |
|------|------|-------------|
| `get_total_fixed_deposits` | READ | Returns count and total value of FDs for a customer |
| `book_fixed_deposit` | WRITE | Creates a new fixed deposit |

## Usage

```bash
make build IMAGE_REPO=australia-southeast1-docker.pkg.dev/field-engineering-apac/kasunt
make push  IMAGE_REPO=australia-southeast1-docker.pkg.dev/field-engineering-apac/kasunt
make deploy
```
