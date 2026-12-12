import requests
import pandas as pd
from urllib.parse import unquote


url = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtFcst"  #초단기 예보조회


params = {
    "serviceKey": unquote("1ed15178a53c860e8cdb5f220c0ffbe1125dd5d8fd395064feca6fc9dcf7d2ec"),   # %2B·%3D 같은 인코딩을 풀어서 넣기
    "pageNo": "1",
    "numOfRows": "60",       # 6시간 × 10개 항목 = 60개 모두 받기
    "dataType": "JSON",      # 응답을 JSON으로 받기 (기본값은 XML)
    "base_date": "20261212", # 발표 날짜(오늘)
    "base_time": "0630",     # 발표 시각 — 매시 30분 (가장 최근 발표)
    "nx": "60",             # 예보 지점 격자 X 좌표
    "ny": "127"             # 예보 지점 격자 Y 좌표 (60, 127 = 서울 종로구)
}

res = requests.get(url, params=params)
data = res.json()                          # JSON 응답 → 딕셔너리
print(data)                              # 받은 JSON 전체를 먼저 확인

if "response" not in data:               # 오류 응답이면 내용을 보고 멈추기
    print("오류 응답:", data)
else:
    print(data["response"]["header"]["resultMsg"])
    items = data["response"]["body"]["items"]["item"]   # 예보 목록(리스트)
    print(len(items))                       # 받은 예보 개수
    print(items[0])                            # 첫 번째 예보 하나
    for item in items:                         # 예보 목록을 하나씩 출력
        print(item)

    df = pd.DataFrame(items)                   # 리스트 → 데이터프레임
    print(df)
    # 기온만 추출
    tmp = df[df["category"] == "T1H"]          # 기온(T1H)만 골라내기
    print(tmp)
    print(tmp[["fcstDate", "fcstTime", "fcstValue"]].head())