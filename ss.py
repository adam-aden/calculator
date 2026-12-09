import tkinter as tk

root = tk.Tk()
root.title("เครื่องคิดเลข")
root.geometry("280x360")

# 1. สร้างช่องแสดงข้อมูล
display = tk.Entry(root, font=("Arial", 22), justify="right", bd=8, relief=tk.RIDGE)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=12, sticky="nsew")


# 2. ฟังก์ชันกดปุ่มตัวเลข/เครื่องหมาย เพื่อนำไปต่อท้ายในช่องข้อมูล
def press_key(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + str(value))


# ฟังก์ชันล้างหน้าจอ (C)
def clear_display():
    display.delete(0, tk.END)


# ฟังก์ชันคำนวณผลลัพธ์ (=)
def calculate():
    try:
        result = str(eval(display.get()))
        display.delete(0, tk.END)
        display.insert(0, result)
    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# 3. สร้างปุ่มตัวเลขและปุ่มดำเนินการแบบวนลูป
buttons = [
    ("7", 1, 0),
    ("8", 1, 1),
    ("9", 1, 2),
    ("/", 1, 3),
    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),
    ("*", 2, 3),
    ("1", 3, 0),
    ("2", 3, 1),
    ("3", 3, 2),
    ("-", 3, 3),
    ("C", 4, 0),
    ("0", 4, 1),
    ("=", 4, 2),
    ("+", 4, 3),
]

for text, row, col in buttons:
    if text == "C":
        cmd = clear_display
    elif text == "=":
        cmd = calculate
    else:
        cmd = lambda val=text: press_key(val)

    btn = tk.Button(root, text=text, font=("Arial", 16), command=cmd)
    btn.grid(row=row, column=col, padx=4, pady=4, sticky="nsew")

# ทำให้แถวและคอลัมน์ขยายตามขนาดหน้าต่าง
for i in range(5):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()