# TypeError
try:
    print('20' + 20)
except TypeError:
    print("자료형 오류 발생!")


#ZeroDivisionError
try:
    print(10 / 0)
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다.")

# NameError 변수에 값이 할당되지 않음
try:
    msg = "Good Luck!" + friend
except NameError as e:
    print("변수가 정의되지 않았습니다.", e)


# raise - 예외를 사용하는 쪽에 미룸(의도적 발행)
def set_age(age):
    if age < 0:
        raise ValueError("나이는 0 이상이어야 합니다.")
    print("나이:", age)

try: 
    set_age(-4)
except ValueError as e:
    print("오류", e)