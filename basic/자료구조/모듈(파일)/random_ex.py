# 랜덤 모듈 임포트(random.py)
# random(), randint(), choice()
import random
'''
# 0.0 <= 랜덤값(실수) < 1.0
print(random.random())


# 시드 설정 - 한번 무작위로 설정
random.seed(11) # 아무 숫자
print(random.random())
'''

# 1 ~ 10사이의 정수 생성(난수, 무작위수)
print(random.randint(1, 10))

# 동전 던지기
coin = random.randint(0, 1)
print(coin)
if coin == 0:
    print("앞면")
else:
    print("뒷면")

# 리스트에서 랜덤하게 선택
fruits = ["apple", "banana", "peach"]
print(random.choice(fruits))

# 동전
coin = random.choice(["앞면", "뒷면"])
print(coin)
