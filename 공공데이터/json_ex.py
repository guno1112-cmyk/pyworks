import json

# 파이썬 딕셔너리
data = {
    "name": "오상식",
    "age": 45,
    "isStuent": False,
    "hobbies": ["독서", "등산", "달리기"]

}

#객체 -> json(문자열)
#ensure_ascii=False: 한글 깨침 방지
text = json.dumps(data, ensure_ascii=False)
print(text)


#json -> 객체
obj = json.loads(text)
print(obj["name"])   #오상식
print(obj["hobbies"][0])   #독서

#json 파일을 저장
with open("datas/person.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False)

#json 파일을 읽기
with open("datas/person.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)
