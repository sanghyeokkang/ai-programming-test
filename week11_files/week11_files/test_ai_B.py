import pytest

from load_scores import load_scores


def test_loads_valid_scores_from_string_path_and_keeps_duplicates(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text(
        "name,score\n"
        "민수,0\n"
        "영희,100\n"
        "민수,80\n"
        "\n",
        encoding="utf-8",
    )

    result = load_scores(str(path))

    assert isinstance(result, tuple)
    assert result == ([("민수", 0), ("영희", 100), ("민수", 80)], [])


def test_header_only_file_returns_empty_lists(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text("name,score\n", encoding="utf-8")

    assert load_scores(path) == ([], [])


def test_missing_file_raises_file_not_found_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


@pytest.mark.parametrize(
    ("row", "reason"),
    [
        ("NoScore", "열 개수가 2가 아님"),
        ("Too,Many,Columns", "열 개수가 2가 아님"),
        (",90", "이름이 비어 있음"),
        ("Kim,", "점수가 비어 있음"),
        ("Lee,not-an-integer", "점수가 정수가 아님"),
        ("Low,-1", "점수가 0~100 밖"),
        ("High,101", "점수가 0~100 밖"),
    ],
)
def test_invalid_data_is_skipped_and_recorded(tmp_path, row, reason):
    path = tmp_path / "scores.csv"
    path.write_text(f"name,score\n{row}\n", encoding="utf-8")

    kept, skipped = load_scores(path)

    assert kept == []
    assert skipped == [(2, row, reason)]
