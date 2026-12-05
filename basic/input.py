# 입력 처리 - input(입력할 내용)
'''
# print("이름을 입력하세요")
print("이름을 입력하세요.")
name = input()   #사용자 입력

print(name)
'''
'''
name = input("이름을 입력하세요: ")
print(name)


number = input("숫자를 입력하세요: ")  #input 함수는 모든 입력값을 문자로 인식한다.
print(type(number))
print(int(number))  #int(문자)- 문자를 숫자로 변환
#print(number +1 )
print(int(number) + 1)


# 사각형의 넓이 계산 (넓이 = 가로길이 x 세로길이)
width = int(input("가로 입력: "))   #입력값이 소수일 때는 float
height = int(input("세로 입력: "))  #입력값이 정수일 때는 int

#계산
area = width * height

#출력
print(f"넓이: {area}cm")
'''

# 신호등에 색상에 따른 분류
signal = input('신호등의 색상 입력("빨강", "노랑", "녹색"): ') # ""와 ''로 구분해서 쓸 것. "" 먼저 나오면 다음은 ''

if signal == "빨강":
    print("멈추세요!")
elif signal == "노랑":
    print("주의하세요!")
elif signal == "녹색":
    print("건너가세요!")
else:
    print("신호등에 없는 색상입니다.!")