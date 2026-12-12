import pandas as pd

df = pd.read_excel("직원명단.xlsx")
print(df)

# 부서별 요약표
# reset_index() - 부서가 열로 나오고 0 1 2 3 번호
# agg() - 한번에 여러개 계산
summary = df.groupby("부서")["월급"].agg(["sum", "mean"]).reset_index()


# 컬럼 이름 변경
summary.columns = ["부서", "월급합계", "월급평균"]
print(summary)

#엑셀 파일 안에 "요약" 시트 + 부서별 시트 저장
with pd.ExcelWriter("직원현황.xlsx") as writer:
    summary.to_excel(writer, sheet_name="요약", index = False)
    for name, gorup in df.groupby("부서"):
    group.to_excel(writer, sheet_name=name, index = False)
