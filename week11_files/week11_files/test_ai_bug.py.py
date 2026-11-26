import pytest

from bug3_logic import find_max


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([70, 85, 60], 85),
        ([30, 20, 10], 30),
        ([4, 4, 4], 4),
        ([-9, -3, -7], -3),
    ],
)
def test_find_max_returns_largest_score(scores, expected):
    assert find_max(scores) == expected


def test_find_max_with_one_score():
    assert find_max([42]) == 42


def test_find_max_with_two_scores():
    assert find_max([3, 9]) == 9


def test_find_max_when_last_score_is_largest():
    assert find_max([10, 20, 30]) == 30


def test_find_max_with_empty_list_raises_index_error():
    with pytest.raises(IndexError):
        find_max([])
