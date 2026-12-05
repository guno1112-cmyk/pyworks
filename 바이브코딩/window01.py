
# py Qty
from tkinter import *

root = Tk()  #객체 생성 - 기본 창 생성
root.title("첫 GUI 프로그램")
root.geometry("300x150")

Label(root, text="안녕하세요").pack(pady=10) # 라벨 배치
Button(root, text="확인").pack()   # 버튼 배치

Button(root, text="왼쪽").pack(side=LEFT, padx=20)
Button(root, text="오른쪽").pack(side=RIGHT, padx=20)


root.mainloop()
