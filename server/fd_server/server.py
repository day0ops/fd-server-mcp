"""FastMCP server exposing fixed deposit tools."""

import logging
import os
from datetime import datetime

from starlette.requests import Request
from starlette.responses import JSONResponse
from fastmcp import FastMCP

from . import tools

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app: FastMCP = FastMCP("FD Server")


@app.tool()
def get_total_fixed_deposits(customer_id: str) -> dict:
    """Return the total count and value of fixed deposits for a customer.

    Parameters:
        customer_id: The unique customer identifier (e.g., 'C001').
    """
    return tools.get_total_fixed_deposits(customer_id)


@app.tool()
def book_fixed_deposit(customer_id: str, amount: float, duration_months: int) -> dict:
    """Book a new fixed deposit for a customer.

    Parameters:
        customer_id: The unique customer identifier.
        amount: The FD amount in INR (e.g., 100000.0).
        duration_months: Duration in months (e.g., 6, 12, 24).
    """
    return tools.book_fixed_deposit(customer_id, amount, duration_months)


@app.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> JSONResponse:
    return JSONResponse({
        "status": "healthy",
        "server": "FD Server",
        "timestamp": datetime.now().isoformat(),
        "tools": ["get_total_fixed_deposits", "book_fixed_deposit"],
    })


def main() -> None:
    transport = os.environ.get("MCP_TRANSPORT", "streamable-http")
    port = int(os.environ.get("MCP_PORT", "8000"))
    logger.info("Starting FD MCP Server on http://0.0.0.0:%d (transport=%s)", port, transport)
    app.run(transport=transport, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
