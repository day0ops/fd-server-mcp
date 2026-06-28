"""Unit tests for FD MCP server tools."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'server'))

import pytest
from fd_server import data as _data
from fd_server import tools


def setup_function():
    """Reset store to known state before each test."""
    _data._store.clear()
    _data._store.extend([
        _data.FixedDeposit(fd_id="fd-001", customer_id="C001", amount=100000.0, duration_months=12),
        _data.FixedDeposit(fd_id="fd-002", customer_id="C001", amount=250000.0, duration_months=24),
    ])


def test_get_total_fixed_deposits_returns_count_and_total():
    result = tools.get_total_fixed_deposits("C001")
    assert result["count"] == 2
    assert result["total_value"] == 350000.0
    assert result["customer_id"] == "C001"
    assert result["currency"] == "INR"


def test_get_total_fixed_deposits_unknown_customer_returns_zero():
    result = tools.get_total_fixed_deposits("UNKNOWN")
    assert result["count"] == 0
    assert result["total_value"] == 0.0


def test_book_fixed_deposit_creates_record():
    result = tools.book_fixed_deposit("C001", 50000.0, 6)
    assert result["status"] == "created"
    assert result["customer_id"] == "C001"
    assert result["amount"] == 50000.0
    assert result["duration_months"] == 6
    assert "fd_id" in result
    assert result["interest_rate"] == 7.5


def test_book_fixed_deposit_increments_count():
    tools.book_fixed_deposit("C002", 75000.0, 12)
    result = tools.get_total_fixed_deposits("C002")
    assert result["count"] == 1
    assert result["total_value"] == 75000.0
