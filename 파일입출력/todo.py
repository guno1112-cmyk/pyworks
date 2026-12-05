# 할 일을 계속 입력받아 파일에 저장합니다.
while True:
    todo = input("오늘 할 일 (끝내려면 빈 줄): ")

    # 빈 줄을 입력하면 입력을 마칩니다.
    if todo == "":
        break

    # 할 일을 파일 끝에 한 줄씩 추가합니다.
    with open("todo.txt", "a", encoding="utf-8") as file:
        file.write(todo + "\n")

# 저장된 할 일 전체를 읽습니다.
with open("todo.txt", "r", encoding="utf-8") as file:
    todos = file.readlines()

# 할 일을 번호와 함께 화면에 보여 줍니다.
print("\n오늘의 할 일")
for number, todo in enumerate(todos, start=1):
    print(f"{number}. {todo.strip()}")