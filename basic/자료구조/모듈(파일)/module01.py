
'''
# 달력 (calendar.py)
import calendar

# 2026년 전체 달력
calendar.prcal(2026)

# 2026년 전체 달력
calendar.prmonth(2026, 11)
'''

# 날짜와 시간 - datetime, date
from datetime import datetime, date  #from 모듈이름  import 모듈이름

# 현재 날짜와 시간
now = datetime.now()
print(now)

# 오늘 날짜만
today = date.today()
print("오늘: ", today)

# 12.25일 크리스마스 출력
the_day = date(2026, 12, 25)
print(the_day)

# 날짜 차이 계산
date_diff = the_day - today
print('D-Day:', date_diff.days) # .days는 date_diff의 속성

