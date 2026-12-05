import math
import tkinter as tk
from tkinter import messagebox, ttk


UNIT_FACTORS = {
    "길이": {
        "밀리미터 (mm)": 0.001,
        "센티미터 (cm)": 0.01,
        "미터 (m)": 1.0,
        "킬로미터 (km)": 1000.0,
        "인치 (in)": 0.0254,
        "피트 (ft)": 0.3048,
        "마일 (mi)": 1609.344,
    },
    "무게": {
        "밀리그램 (mg)": 0.000001,
        "그램 (g)": 0.001,
        "킬로그램 (kg)": 1.0,
        "온스 (oz)": 0.028349523125,
        "파운드 (lb)": 0.45359237,
    },
}

TEMPERATURE_UNITS = ("섭씨 (°C)", "화씨 (°F)", "켈빈 (K)")
UNIT_OPTIONS = {
    **{category: tuple(units) for category, units in UNIT_FACTORS.items()},
    "온도": TEMPERATURE_UNITS,
}


def convert_value(value: float, category: str, from_unit: str, to_unit: str) -> float:
    if not math.isfinite(value):
        raise ValueError("유한한 숫자를 입력해 주세요.")

    if category == "온도":
        if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
            raise ValueError("지원하지 않는 온도 단위입니다.")

        if from_unit == "섭씨 (°C)":
            celsius = value
        elif from_unit == "화씨 (°F)":
            celsius = (value - 32) * 5 / 9
        else:
            celsius = value - 273.15

        if celsius < -273.15:
            raise ValueError("절대영도보다 낮은 온도는 변환할 수 없습니다.")

        if to_unit == "섭씨 (°C)":
            return celsius
        if to_unit == "화씨 (°F)":
            return celsius * 9 / 5 + 32
        return celsius + 273.15

    try:
        units = UNIT_FACTORS[category]
        return value * units[from_unit] / units[to_unit]
    except KeyError as error:
        raise ValueError("지원하지 않는 단위입니다.") from error


def main() -> None:
    root = tk.Tk()
    root.title("단위변환기")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=20)
    frame.grid(row=0, column=0, sticky="nsew")
    frame.columnconfigure(0, weight=1)
    frame.columnconfigure(1, weight=1)

    ttk.Label(frame, text="단위변환기", font=("", 16, "bold")).grid(
        row=0, column=0, columnspan=2, pady=(0, 16)
    )

    category_var = tk.StringVar(value="길이")
    from_unit_var = tk.StringVar()
    to_unit_var = tk.StringVar()
    value_var = tk.StringVar()
    result_var = tk.StringVar(value="변환할 값을 입력해 주세요.")

    ttk.Label(frame, text="종류").grid(row=1, column=0, sticky="w", pady=4)
    category_box = ttk.Combobox(
        frame,
        textvariable=category_var,
        values=tuple(UNIT_OPTIONS),
        state="readonly",
        width=24,
    )
    category_box.grid(row=1, column=1, sticky="ew", pady=4)

    ttk.Label(frame, text="변환 전 단위").grid(row=2, column=0, sticky="w", pady=4)
    from_unit_box = ttk.Combobox(
        frame, textvariable=from_unit_var, state="readonly", width=24
    )
    from_unit_box.grid(row=2, column=1, sticky="ew", pady=4)

    ttk.Label(frame, text="변환 후 단위").grid(row=3, column=0, sticky="w", pady=4)
    to_unit_box = ttk.Combobox(
        frame, textvariable=to_unit_var, state="readonly", width=24
    )
    to_unit_box.grid(row=3, column=1, sticky="ew", pady=4)

    ttk.Label(frame, text="값").grid(row=4, column=0, sticky="w", pady=4)
    value_entry = ttk.Entry(frame, textvariable=value_var, width=27)
    value_entry.grid(row=4, column=1, sticky="ew", pady=4)

    def update_units(_event: object = None) -> None:
        units = UNIT_OPTIONS[category_var.get()]
        from_unit_box.configure(values=units)
        to_unit_box.configure(values=units)
        from_unit_var.set(units[0])
        to_unit_var.set(units[1] if len(units) > 1 else units[0])
        result_var.set("변환할 값을 입력해 주세요.")

    def convert() -> None:
        try:
            value = float(value_var.get().strip())
            result = convert_value(
                value, category_var.get(), from_unit_var.get(), to_unit_var.get()
            )
        except ValueError as error:
            messagebox.showerror("입력 오류", str(error), parent=root)
            return

        result_var.set(f"결과: {result:.12g} {to_unit_var.get()}")

    category_box.bind("<<ComboboxSelected>>", update_units)
    update_units()

    ttk.Button(frame, text="변환", command=convert).grid(
        row=5, column=0, columnspan=2, sticky="ew", pady=(12, 8)
    )
    ttk.Label(frame, textvariable=result_var, wraplength=340).grid(
        row=6, column=0, columnspan=2, sticky="w", pady=(4, 0)
    )

    value_entry.bind("<Return>", lambda _event: convert())
    value_entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()
