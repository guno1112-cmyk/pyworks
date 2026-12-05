# 반복문 - for문
'''
# 시작값, 종료값
print(range(0, 5))

#list() - 리스트(여러개의 자료 저장) 함수
print(list(range(0, 5))) #[0, 1, 2, 3, 4]
print(list(range(1, 10)))


# 안녕하세요. 10번 출력
for x in range(1, 11, 2):
    print("안녕하세요~.", str(x) + "번째")

# 숫자 1 ~ 10까지 출력

for x in range(1, 11):
    print(x)
    

# 숫자 1 ~ 10까지 홀수만 출력 
for x in range(1, 11, 2):
    print(x)


# 숫자 1 ~ 10까지 짝수만 출력 
for x in range(2, 11, 2):
    print(x)
'''

# 숫자 1 ~ 10까지 짝수만 출력 (if문 사용)
for x in range(1, 11):   # 증가값 1은 생략 가능
    if x % 2 ==0:
     print(x)