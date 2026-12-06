"""Lab 8 H1: edge-case tests proving and hardening AI-generated status_note() from Lab 7."""

import pytest

from ui.api_client import ChatResult
from ui.logic import status_note


def test_status_note_normal_and_priority():
    assert status_note(ChatResult(ok=True)) is None
    degraded_note = status_note(ChatResult(ok=True, degraded=True))
    assert degraded_note is not None and "source document" in degraded_note
    both_note = status_note(ChatResult(ok=True, escalate=True, degraded=True))
    assert both_note is not None and "Training Office" in both_note


def test_status_note_vietnamese_answer_text():
    res_ok = ChatResult(ok=True, answer="Sinh viên cần tối thiểu 120 tín chỉ để đăng ký khóa luận.")
    assert status_note(res_ok) is None
    res_degraded = ChatResult(ok=True, answer="Phòng Đào tạo làm việc tại I.101.", degraded=True)
    assert "source document" in status_note(res_degraded)


def test_status_note_failed_request_returns_none():
    failed = ChatResult(ok=False, error="Không thể kết nối tới máy chủ.", escalate=True, degraded=True)
    assert status_note(failed) is None


@pytest.mark.parametrize("empty_value", ["", [], {}])
def test_status_note_rejects_empty_input(empty_value):
    with pytest.raises(TypeError, match="ChatResult"):
        status_note(empty_value)


@pytest.mark.parametrize(
    "bad_input",
    [
        0,
        10**18,
        ChatResult(ok=True, escalate=0),
        ChatResult(ok=True, degraded=10**18),
    ],
)
def test_status_note_rejects_zero_and_very_large_values(bad_input):
    with pytest.raises(TypeError):
        status_note(bad_input)


@pytest.mark.parametrize(
    "vn_or_str_input",
    [
        "Không tìm thấy tài liệu chính thức",
        ChatResult(ok=True, escalate="không"),
        ChatResult(ok=True, degraded="false"),
    ],
)
def test_status_note_rejects_vietnamese_text_and_string_flags(vn_or_str_input):
    with pytest.raises(TypeError):
        status_note(vn_or_str_input)


@pytest.mark.parametrize(
    "wrong_type",
    [
        None,
        ChatResult(ok="true", escalate=False, degraded=False),
    ],
)
def test_status_note_rejects_none_and_wrong_flag_types(wrong_type):
    with pytest.raises(TypeError):
        status_note(wrong_type)
