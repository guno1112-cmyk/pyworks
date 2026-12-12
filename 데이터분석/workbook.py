from openpyxl import Workbook

# 새 엑셀 파일 만들고 쓰기
wb = Workbook()
ws = wb.active
ws.title = "출석부" # 시트 이름 "출석부"


wb.save("출석부.xlsx")


ws["A1"] = "이름"
ws["B1"] = "출석일수"
ws.append(["김민준", 5])
ws.append(["이서연", 4])
ws.append(["박지훈", 5])

wb.save("출석부.xlsx")