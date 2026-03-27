import pytest
from unittest.mock import Mock
from src.order_service import OrderService
from src.payment_gateway import PaymentResult

def test_place_order_when_charge_succeeds_return_true():
    gateway = Mock()
    gateway.charge.return_value = PaymentResult(True, "TXT-001", None)
    service = OrderService(gateway)

    result = service.place_order("ORD-001", 100.0, "USD")

    assert result is True

def test_place_order_when_charge_fails_return_false():
    gateway = Mock()
    gateway.charge.return_value = PaymentResult(False, None, "Insufficient funds")
    service = OrderService(gateway)

    result = service.place_order("ORD-002", 50.0, "USD")

    assert result is False

def test_place_order_call_gateway_once_with_correct_amount():
    gateway = Mock()
    gateway.charge.return_value = PaymentResult(True, "TXT-0003", None)
    service = OrderService(gateway)

    service.place_order("ORD-0003", 200.0, "VND")

    gateway.charge.assert_called_once_with(200.0, "VND")