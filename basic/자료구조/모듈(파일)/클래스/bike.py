# 필수 메서드 - 생성:__init__(), 정보:__str__()

class Bike:
    def __init__(self, color, gears):
        self.color = color
        self.gears = gears

    def __str__(self):
        return f"{self.color} 자전거(기어{self.gears})"


# 자전거 객체 생성
bike1 = Bike("노랑", 5)
print(bike1)  # 노랑 자전거(기어5)


# 자전거 3대 생성 - 리스트
print("********** 자전거 리스트 **********")
bike_list = [
    Bike("핑크색", 7),
    Bike("하늘정", 6),
    Bike("검정색", 3)
]

for bike in bike_list:
    print(bike)

print("총 자전거 수:", len(bike_list))  # 3