"""Tool implementations for the FD MCP server."""

from .data import get_fds_for_customer, add_fd


def get_total_fixed_deposits(customer_id: str) -> dict:
    """Return count and total value of fixed deposits for a customer."""
    fds = get_fds_for_customer(customer_id)
    total_value = sum(fd.amount for fd in fds)
    return {
        "customer_id": customer_id,
        "count": len(fds),
        "total_value": total_value,
        "currency": "INR",
    }


def book_fixed_deposit(customer_id: str, amount: float, duration_months: int) -> dict:
    """Create a new fixed deposit for a customer."""
    fd = add_fd(customer_id, amount, duration_months)
    return {
        "fd_id": fd.fd_id,
        "customer_id": fd.customer_id,
        "amount": fd.amount,
        "duration_months": fd.duration_months,
        "interest_rate": fd.interest_rate,
        "status": "created",
    }
