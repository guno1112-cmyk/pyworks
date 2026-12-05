import tkinter as tk


TERMS = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
    "CPU": "컴퓨터의 중앙처리장치",
    "함수": "특정 작업을 수행하는 코드의 집합",
    "RAM": "컴퓨터의 주기억장치",
}


def search_term() -> None:
    word = search_entry.get().strip().upper()
    meaning = TERMS.get(word, "사전에 없는 단어입니다.")
    result_label.config(text=meaning)


root = tk.Tk()
root.title("컴퓨터 용어 사전")
root.resizable(False, False)

tk.Label(root, text="검색할 단어를 입력하세요.").grid(
    row=0, column=0, columnspan=2, padx=12, pady=(12, 6), sticky="w"
)

search_entry = tk.Entry(root, width=30)
search_entry.grid(row=1, column=0, padx=(12, 6), pady=6)
search_entry.bind("<Return>", lambda event: search_term())

tk.Button(root, text="검색", command=search_term).grid(
    row=1, column=1, padx=(0, 12), pady=6
)

result_label = tk.Label(root, text="", wraplength=320, justify="left")
result_label.grid(row=2, column=0, columnspan=2, padx=12, pady=(6, 12), sticky="w")

search_entry.focus_set()
root.mainloop()
