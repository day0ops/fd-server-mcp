"""In-memory fixed deposit store with pre-seeded sample data."""

from dataclasses import dataclass
from typing import List
import uuid


@dataclass
class FixedDeposit:
    fd_id: str
    customer_id: str
    amount: float
    duration_months: int
    interest_rate: float = 7.5


_store: List[FixedDeposit] = [
    FixedDeposit(fd_id="fd-001", customer_id="C001", amount=100000.0, duration_months=12),
    FixedDeposit(fd_id="fd-002", customer_id="C001", amount=250000.0, duration_months=24),
    FixedDeposit(fd_id="fd-003", customer_id="C002", amount=50000.0, duration_months=6),
]


def get_fds_for_customer(customer_id: str) -> List[FixedDeposit]:
    return [fd for fd in _store if fd.customer_id == customer_id]


def add_fd(customer_id: str, amount: float, duration_months: int) -> FixedDeposit:
    fd = FixedDeposit(
        fd_id=str(uuid.uuid4()),
        customer_id=customer_id,
        amount=amount,
        duration_months=duration_months,
    )
    _store.append(fd)
    return fd
