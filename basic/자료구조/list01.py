'''
리스트
 - 여러개의 데이터를 저장하는 자료구조
 - 순서가 있다.

cart = "라면"  # 변수
carts = ["라면", "달걀", "토마토"]  #리스트
print(cart)
print(carts)

print(carts[0])
print(carts[1])
print(carts[2])
print(carts[-1])

# 전체 요소 출력
carts = ["라면", "달걀", "토마토"]  #리스트
for item in carts:
    print(item)


seasons = [] # 빈 리스트

# 요소 추가 함수 - append(요소)
seasons.append("봄")
seasons.append("여름")
seasons.append("가을")
seasons.append("겨울")

print(seasons)  # ['봄', '여름', '가을', '겨울']

# 전체 요소 출력
for season in seasons:
    print(season)


# 숫자를 저장하는 리스트
floor = 9  # 변수
print(floor)


floors = [3, 5, 9]  # 리스트
print(floors[2])  #9

# 리스트의 요소로 4를 추가
floors.append(4)  # 맨뒤에 추가
print(floors)  # [3, 5, 9, 4] - 객체 출력

floors.insert(1, 4)
print(floors)

# for문 사용 - 전체 출력
for floor in floors:
    print(floor)

for floor in floors:
    print(floor, end=' ')
'''


# 빈 리스트 생성
result = []  # 빈 리스트
result.append("가위")
result.append("바위")
result.append("보")
print(result)