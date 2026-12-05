# 딕셔너리 - 키-값의 쌍으로 데이터를 저장
student = {"name": "한국인", "grade": 3}
print(student)  # {'name': '한국인', 'grade': 3}
print(student.keys())  # dict_keys(['name', 'grade'])
print(student.values())  # dict_values(['한국인', 3])
print(student.items())  #dict_items([('name', '한국인'), ('grade', 3)])

name = student["name"]
print(name)  #한국인
print(student["grade"])  #3

# 요소 추가
student["city"] = "서울"
print(student)  #{'name': '한국인', 'grade': 3, 'city': '서울'}

# 요소 삭제 - grade 삭제
del student["grade"]
print(student) # {'name': '한국인', 'city': '서울'}


#for문 출력
for key in student:
    print(key, student[key])


# for문 방법2
for key, val in student.items():
    print(f"{key}: {val}")
