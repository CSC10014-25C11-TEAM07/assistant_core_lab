import pytest

from mini_search import build_index, search


@pytest.fixture
def index():
    return build_index({"D1": "thesis credits", "D2": "retake credits"})


def test_search_empty_query_returns_no_results(index):
    assert search(index, "") == []


def test_search_with_zero_limit_returns_no_results(index):
    assert search(index, "credits", k=0) == []


def test_search_with_large_limit_returns_all_matches_in_order(index):
    assert search(index, "credits", k=10**50) == [("D1", 1), ("D2", 1)]


def test_search_matches_vietnamese_query_with_accents():
    index = build_index({"D1": "Quy định khóa luận", "D2": "Phòng Đào tạo"})

    assert search(index, "KHÓA LUẬN") == [("D1", 2)]


def test_search_rejects_non_integer_limit(index):
    with pytest.raises(TypeError):
        search(index, "credits", k=1.5)