
'''# 1부터 10까지의 출력
for i in range(1, 11):
    print(i)

#1부터 10까지의 합 출력
total = 0
for i in range(1, 11):
    total += i
print(total)

# 1부터 10까지의 짝수의 합
even_total = sum(i for i in range(1, 11) if i % 2 == 0)
print(even_total)
'''

# if문
# 나이가 15세이상 이면 "관람가 등급"
age = 17
if age > 15:
    print("관람가 등급")
print(f"나이는 {age}세 입니다.")
