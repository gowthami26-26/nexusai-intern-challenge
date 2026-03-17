import pytest
from engine import should_escalate, CustomerContext


def test_low_confidence():
    """Escalate when confidence is below threshold"""
    ctx = CustomerContext([], False, False, True)
    result = should_escalate(ctx, 0.5, 0.0, "billing")
    assert result[0] is True


def test_angry_customer():
    """Escalate when sentiment is very negative"""
    ctx = CustomerContext([], False, False, True)
    result = should_escalate(ctx, 0.9, -0.8, "billing")
    assert result[0] is True


def test_repeat_complaint():
    """Escalate when same issue appears multiple times"""
    ctx = CustomerContext(["network", "network", "network"], False, False, True)
    result = should_escalate(ctx, 0.9, 0.0, "network")
    assert result[0] is True


def test_service_cancellation():
    """Always escalate cancellation requests"""
    ctx = CustomerContext([], False, False, True)
    result = should_escalate(ctx, 0.9, 0.0, "service_cancellation")
    assert result[0] is True


def test_vip_overdue():
    """Escalate VIP customers with overdue billing"""
    ctx = CustomerContext([], True, True, True)
    result = should_escalate(ctx, 0.9, 0.0, "billing")
    assert result[0] is True


def test_incomplete_data():
    """Escalate when data is incomplete and confidence is low"""
    ctx = CustomerContext([], False, False, False)
    result = should_escalate(ctx, 0.7, 0.0, "billing")
    assert result[0] is True


# Edge Case 1
def test_no_escalation():
    """Do not escalate when everything is normal"""
    ctx = CustomerContext([], False, False, True)
    result = should_escalate(ctx, 0.9, 0.0, "billing")
    assert result[0] is False


# Edge Case 2
def test_multiple_conditions():
    """Ensure strongest rule (cancellation) wins"""
    ctx = CustomerContext(["billing"]*3, True, True, False)
    result = should_escalate(ctx, 0.9, 0.0, "service_cancellation")
    assert result[1] == "service_cancellation"