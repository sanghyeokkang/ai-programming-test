import pytest

from load_scores import load_scores


def test_loads_valid_scores_and_keeps_duplicate_names(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text(
        "name,score\n"
        "  민수  , 0 \n"
        "영희,100\n"
        "민수,75\n",
        encoding="utf-8-sig",
    )

    kept, skipped = load_scores(path)

    assert kept == [("민수", 0), ("영희", 100), ("민수", 75)]
    assert skipped == []


def test_header_only_file_returns_empty_lists(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text("name,score\n", encoding="utf-8")

    assert load_scores(path) == ([], [])


def test_missing_file_raises_file_not_found_error(tmp_path):
    path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_scores(path)


def test_skips_invalid_rows_with_line_numbers_and_reasons(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text(
        "name,score\n"
        ",90\n"
        "A,\n"
        "B,not-a-number\n"
        "C,-1\n"
        "D,101\n"
        "E\n"
        "F,80,extra\n"
        "\n"
        "G,80\n",
        encoding="utf-8",
    )

    kept, skipped = load_scores(path)

    assert kept == [("G", 80)]
    assert skipped == [
        (2, ",90", "이름이 비어 있음"),
        (3, "A,", "점수가 비어 있음"),
        (4, "B,not-a-number", "점수가 정수가 아님"),
        (5, "C,-1", "점수가 0~100 밖"),
        (6, "D,101", "점수가 0~100 밖"),
        (7, "E", "열 개수가 2가 아님"),
        (8, "F,80,extra", "열 개수가 2가 아님"),
    ]
