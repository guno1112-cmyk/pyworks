import json
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


dic = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
    "CPU": "컴퓨터의 중앙처리장치",
    "함수": "특정 작업을 수행하는 코드의 집합",
    "RAM": "컴퓨터의 주기억장치",
}

data_path = Path(__file__).with_name("컴퓨터용어사전_v2.json")
if data_path.exists():
    with data_path.open(encoding="utf-8") as file:
        saved_dic = json.load(file)
    if not isinstance(saved_dic, dict) or any(
        not isinstance(word, str) or not isinstance(description, str)
        for word, description in saved_dic.items()
    ):
        raise ValueError(f"사전 데이터 형식이 올바르지 않습니다: {data_path}")
    dic.update(saved_dic)

def search_word():
    key = word_entry.get().strip().upper()
    if not key:
        messagebox.showwarning("입력 확인", "검색할 단어를 입력해주세요.")
        word_entry.focus_set()
        return

    if key not in dic:
        description_entry.delete(0, tk.END)
        status_text.set("사전에 없는 단어입니다. 뜻을 입력한 후 등록 버튼을 누르세요.")
        return

    description_entry.delete(0, tk.END)
    description_entry.insert(0, dic[key])
    status_text.set("검색 결과입니다.")


def register_word():
    key = word_entry.get().strip().upper()
    description = description_entry.get().strip()

    if not key or not description:
        messagebox.showwarning("입력 확인", "단어와 뜻을 모두 입력해주세요.")
        return

    if key in dic:
        messagebox.showinfo("등록 확인", "이미 등록된 단어입니다.")
        return

    updated_dic = dic.copy()
    updated_dic[key] = description
    try:
        with data_path.open("w", encoding="utf-8") as file:
            json.dump(updated_dic, file, ensure_ascii=False, indent=2)
    except OSError as error:
        messagebox.showerror("저장 오류", f"단어를 저장하지 못했습니다.\n{error}")
        return

    dic[key] = description
    status_text.set("단어가 등록되었습니다.")


root = tk.Tk()
root.title("컴퓨터 용어 사전")
root.geometry("520x220")
root.resizable(False, False)

content = tk.Frame(root, padx=20, pady=20)
content.pack(fill="both", expand=True)

tk.Label(content, text="단어").grid(row=0, column=0, sticky="w", pady=5)
word_entry = tk.Entry(content, width=48)
word_entry.grid(row=0, column=1, columnspan=2, sticky="ew", pady=5)

tk.Label(content, text="뜻").grid(row=1, column=0, sticky="w", pady=5)
description_entry = tk.Entry(content, width=48)
description_entry.grid(row=1, column=1, columnspan=2, sticky="ew", pady=5)

status_text = tk.StringVar()
tk.Label(content, textvariable=status_text, anchor="w").grid(
    row=2, column=0, columnspan=3, sticky="ew", pady=8
)

tk.Button(content, text="검색", command=search_word, width=12).grid(
    row=3, column=1, sticky="e", padx=5
)
tk.Button(content, text="단어 등록", command=register_word, width=12).grid(
    row=3, column=2, sticky="w", padx=5
)

word_entry.bind("<Return>", lambda event: search_word())
word_entry.focus_set()
root.mainloop()
