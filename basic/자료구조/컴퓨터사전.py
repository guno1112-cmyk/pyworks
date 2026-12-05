

print("*** 컴퓨터 용어 사전 ***")

# 딕셔너리 자료
dic = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간", 
    "CPU": "컴퓨터의 중앙처리장치", 
    "함수": "특정 작업을 수행하는 코드이 집합",
    "RAM": "컴퓨터의 주기억장치"
}

while True: 
    word = input("검색할 단어를 입력하세요.")

    # word가 영어인 경우(소문자 -> 대문자)
    key = word.upper()

    if key in dic:
        print(dic[key])
    else:
        print("사전에 없는 단어입니다.")

    confirm = input("계속 검색하시겠습니까?(y/n)")

    # confirm이 영어 대문자 ->
    if confirm.lower() != 'y':
        break