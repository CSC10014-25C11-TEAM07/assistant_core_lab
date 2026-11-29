"""H1 checks for the AI-assisted Lab 6 search function."""
import pytest

from mini_search import build_index, search


@pytest.fixture
def index():
    return build_index({"D2": "retake credits", "D1": "thesis credits"})


def test_empty_query_has_no_matches(index):
    assert search(index, "") == []


def test_zero_limit_has_no_results(index):
    assert search(index, "credits", k=0) == []


def test_very_large_limit_is_bounded_by_matching_documents(index):
    assert search(index, "credits", k=10**100) == [("D1", 1), ("D2", 1)]


def test_vietnamese_text_keeps_accents_and_matches_case_insensitively():
    index = build_index({"VN1": "Học phí khóa luận", "VN2": "Phòng đào tạo"})
    assert search(index, "KHÓA LUẬN") == [("VN1", 2)]


def test_wrong_query_type_raises_type_error(index):
    with pytest.raises(TypeError, match="query must be a string"):
        search(index, None)


@pytest.mark.parametrize("k", [1.5, -1.5, None, "2"])
def test_non_integer_limit_raises_type_error(index, k):
    with pytest.raises(TypeError):
        search(index, "credits", k=k)


def test_negative_limit_has_no_results(index):
    assert search(index, "credits", k=-1) == []


def test_scores_descend_ties_use_document_id_and_zero_scores_are_omitted():
    index = build_index({"D3": "library", "D2": "thesis", "D1": "thesis credits"})
    assert search(index, "thesis credits", k=10) == [("D1", 2), ("D2", 1)]
