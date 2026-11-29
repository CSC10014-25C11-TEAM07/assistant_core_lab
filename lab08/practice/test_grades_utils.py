"""Happy-path tests — they all pass, yet the module has three bugs. Add your regression tests below."""
from grades_utils import add_grade, average, letter, top_n


def test_average_happy():
    assert average([8, 9, 10]) == 9.0


def test_top_n_happy():
    assert top_n({"An": 9, "Binh": 7, "Chi": 8}, 3)[0] == "An"


def test_add_grade_happy():
    assert add_grade("An", 8.0, {}) == {"An": [8.0]}


def test_letter():
    assert [letter(x) for x in (9, 7.5, 6, 4.5, 2)] == ["A", "B", "C", "D", "F"]


# ---- your regression tests (one per bug report) -----------------------------
def test_bug1_average_empty():
    assert average([]) == 0.0

def test_bug2_top_n_returns_exact_count():
    scores = {"An": 7.0, "Binh": 9.5, "Chi": 8.0, "Dung": 6.5}
    result = top_n(scores, 3)
    assert len(result) == 3
    assert result == ["Binh", "Chi", "An"]

def test_bug3_add_grade_isolated_books():
    book1 = add_grade("An", 9.0)
    book2 = add_grade("Binh", 8.0)
    assert book1 == {"An": [9.0]}
    assert "An" not in book2
    assert book2 == {"Binh": [8.0]}
