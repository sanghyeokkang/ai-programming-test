import pandas as pd
from analysis import 정제, 반별평균


# 두 CSV 파일을 각각 한 번씩 읽고 정제한다.
본 = 정제(
    pd.read_csv(
        'scores_2026.csv',
        encoding='utf-8',
        dtype={'학번': str},
        skipinitialspace=True
    )
)

미니 = 정제(
    pd.read_csv(
        'mini.csv',
        encoding='utf-8',
        dtype={'학번': str},
        skipinitialspace=True
    )
)


def test_정제하면_100행이_남는다():
    assert len(본) == 100


def test_반은_두_종류만_남는다():
    assert sorted(본['반'].unique()) == ['1반', '2반']


def test_그룹합이_전체합과_같다():
    그룹합 = 본.groupby('반')['점수'].sum().sum()
    전체합 = 본['점수'].sum()
    assert 그룹합 == 전체합


def test_손계산과_일치한다():
    평균 = 반별평균(미니)

    assert len(미니) == 7
    assert 평균['1반'] == 80.0
    assert 평균['2반'] == 70.0