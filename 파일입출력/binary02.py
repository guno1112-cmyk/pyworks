# 바이너리 파일 - 객체 저장

import pickle
data = {
    "이름": "한강",
    "점수": [90, 80, 75]
}


# 객체 저장
with open("output/data.pk1", "wb") as f1:
    pickle.dump(data, f1)

# 갳체 그대로 복원(읽기)
with open("output/data.pk1", "rb") as f2:
    loaded = pickle.load(f2)

print(loaded)
print(type(loaded))