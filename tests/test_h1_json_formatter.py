import json
import logging
import pytest

from assistant_core.logging_setup import JsonFormatter


def _make_record(msg, extra=None):
    record = logging.LogRecord(
        name="assistant_core",
        level=logging.INFO,
        pathname="test.py",
        lineno=1,
        msg=msg,
        args=(),
        exc_info=None,
    )
    if extra:
        for k, v in extra.items():
            setattr(record, k, v)
    return record


def test_h1_empty_message():
    """Edge case: empty input."""
    formatter = JsonFormatter()
    data = json.loads(formatter.format(_make_record("")))
    assert data["msg"] == ""


def test_h1_zero_latency_preserved():
    """Edge case: zero value (must not be dropped by a falsy check)."""
    formatter = JsonFormatter()
    data = json.loads(formatter.format(_make_record("ok", extra={"latency_ms": 0})))
    assert data["latency_ms"] == 0


def test_h1_very_large_values():
    """Edge case: very large numeric value and long message."""
    formatter = JsonFormatter()
    long_msg = "x" * 100_000
    data = json.loads(
        formatter.format(_make_record(long_msg, extra={"latency_ms": 10**12}))
    )
    assert len(data["msg"]) == 100_000
    assert data["latency_ms"] == 10**12


def test_h1_vietnamese_text():
    """Edge case: Vietnamese Unicode characters."""
    formatter = JsonFormatter()
    msg = "Học phí học kỳ 1 là 9.450.000 VNĐ"
    data = json.loads(formatter.format(_make_record(msg)))
    assert data["msg"] == msg


def test_h1_wrong_types_in_message_and_extra():
    """Edge case: wrong types (non-string msg and non-serializable extra)."""
    formatter = JsonFormatter()

    # Non-string message should still serialize cleanly via getMessage()
    data = json.loads(formatter.format(_make_record(12345)))
    assert data["msg"] == "12345"

    # Non-JSON-serializable extra value should raise TypeError unless handled
    with pytest.raises(TypeError):
        formatter.format(_make_record("bad extra", extra={"session": {1, 2, 3}}))