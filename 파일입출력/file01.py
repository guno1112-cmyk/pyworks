# 파일 쓰기(저장)
f = open("output/file1.txt", "w", encoding="utf-8")
f.write("Hello, World\n")
f.write("겨울비가 온다.\n")
f.write("250\n")
f.close()

# 기존 내용에 추가
f = open("output/file1.txt", "a", encoding="utf-8")
f.write("한 줄 추가.\n")
f.close()


# 파일 읽기

try:
    f = open("output/file1.txt", "r", encoding="utf-8")
    print(f.read())
except FileNotFoundError:
    print("파일이 존재하지 않습니다.")
finally:
    f.close()