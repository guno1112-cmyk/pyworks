from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference

wb = load_workbook("직원현황.xlsx")

# 1. 모든 시트에 같은 서식 적용
for ws in wb.worksheets:
    for cell in ws[1]:                                   # 1행 = 제목 행
        cell.font = Font(bold=True, color="FFFFFF")      # 흰색 굵은 글씨
        cell.fill = PatternFill("solid", fgColor="059669")  # 초록 배경
        cell.alignment = Alignment(horizontal="center")  # 가운데 정렬
    for col in ws.columns:                               # 열마다 반복
        letter = col[0].column_letter                    # 'A', 'B', ...
        ws.column_dimensions[letter].width = 14          # 열 너비
        for cell in col[1:]:
            if type(cell.value) == int:
                cell.number_format = "#,##0"             # 천 단위 쉼표

wb.save("직원현황_서식적용.xlsx")

# 2. 요약 시트에 막대 차트 넣기
ws = wb["요약"]
chart = BarChart()
chart.title = "부서별 평균 월급"
data = Reference(ws, min_col=3, min_row=1, max_row=ws.max_row)   # C열(평균월급)
cats = Reference(ws, min_col=1, min_row=2, max_row=ws.max_row)   # A열(부서)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
ws.add_chart(chart, "F2")                                # F2 셀 위치에 차트

wb.save("직원현황_보고서.xlsx")                          # 새 이름으로 저장
print("완성:", wb.sheetnames)