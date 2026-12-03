import pandas as pd


def 정제(df):
    # 원본을 직접 바꾸지 않도록 복사한다.
    데이터 = df.copy()
    print('시작:', len(데이터))

    # 점수가 비어 있는 행을 제거한다.
    데이터 = 데이터.dropna(subset=['점수'])
    print('빈 칸 제거 후:', len(데이터))

    # 모든 열이 완전히 같은 중복 행을 제거한다.
    데이터 = 데이터.drop_duplicates()
    print('중복 제거 후:', len(데이터))

    # 반과 과목 이름의 앞뒤 공백을 제거한다.
    데이터 = 데이터.copy()
    데이터['반'] = 데이터['반'].str.strip()
    데이터['과목'] = 데이터['과목'].str.strip()
    print('공백 제거 후:', len(데이터))

    # 점수가 0점 이상 100점 이하인 행만 남긴다.
    데이터 = 데이터[
        (데이터['점수'] >= 0) & (데이터['점수'] <= 100)
    ].copy()
    print('범위 밖 제거 후:', len(데이터))

    return 데이터


def 반별평균(df):
    # 반별 점수의 개수, 평균, 중앙값, 최댓값을 구한다.
    통계 = df.groupby('반')['점수'].agg(
        개수='count',
        평균='mean',
        중앙값='median',
        최댓값='max'
    ).round(2)

    print('\n반별 통계')
    print(통계)

    # 반 이름으로 평균을 찾아볼 수 있도록 반환한다.
    return 통계['평균']


if __name__ == '__main__':
    # 성적 파일을 읽는다.
    원본 = pd.read_csv(
        'scores_2026.csv',
        encoding='utf-8',
        dtype={'학번': str},
        skipinitialspace=True
    )

    # 정제 전 원본의 상태를 확인한다.
    print('원본 행과 열:', 원본.shape)
    print('빈 점수 개수:', 원본['점수'].isna().sum())
    print('중복 행 개수:', 원본.duplicated().sum())
    print('반 종류:', 원본['반'].unique())
    print('과목 종류:', 원본['과목'].unique())
    print('점수 최솟값:', 원본['점수'].min())
    print('점수 최댓값:', 원본['점수'].max())

    # 명세서의 순서대로 데이터를 정제한다.
    데이터 = 정제(원본)

    print('\n정제 후 반 종류:', sorted(데이터['반'].unique()))
    print('정제 후 과목 종류:', sorted(데이터['과목'].unique()))

    # 수학 과목만 남긴다.
    수학 = 데이터[데이터['과목'] == '수학']
    print('\n수학 행 수:', len(수학))

    # 1반이면서 90점 이상인 행을 남긴다.
    일반_90점이상 = 데이터[
        (데이터['반'] == '1반') & (데이터['점수'] >= 90)
    ]
    print('1반 90점 이상 행 수:', len(일반_90점이상))

    # 반별 평균과 과목별 반 평균을 구한다.
    print('\n반별 평균')
    print(데이터.groupby('반')['점수'].mean().round(2))

    print('\n과목별 반 평균')
    print(데이터.groupby(['과목', '반'])['점수'].mean().round(2))

    # 반별 통계표를 출력한다.
    반별평균(데이터)

    # 그룹별 합계와 개수가 전체와 같은지 확인한다.
    print('\n합계와 개수 확인')
    print('반별 점수 합계의 합:', 데이터.groupby('반')['점수'].sum().sum())
    print('전체 점수 합계:', 데이터['점수'].sum())
    print('반별 점수 개수의 합:', 데이터.groupby('반')['점수'].count().sum())
    print('정제 후 전체 행 수:', len(데이터))

    # 1반 수학 점수를 출력해 스팟 체크에 사용한다.
    일반_수학 = 데이터[
        (데이터['반'] == '1반') & (데이터['과목'] == '수학')
    ]['점수']

    print('\n스팟 체크: 1반 수학')
    print('점수 목록:', 일반_수학.tolist())
    print('점수 개수:', len(일반_수학))
    print('점수 합계:', 일반_수학.sum())
    print('점수 평균:', 일반_수학.mean())

    # mini.csv를 같은 규칙으로 정제해 손계산과 비교한다.
    미니_원본 = pd.read_csv(
        'mini.csv',
        encoding='utf-8',
        dtype={'학번': str},
        skipinitialspace=True
    )

    print('\nmini.csv 정제')
    미니 = 정제(미니_원본)
    print('mini.csv 정제 후 행 수:', len(미니))
    반별평균(미니)