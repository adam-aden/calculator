import tkinter as tk
from color import *
root = tk.Tk()

root.title('calculator')

data = []
total = []
user = []

def add(num):
    if num == ".":
        if "." in data:
            return
    data.append(str(num))
    user.append(str(num))
    show()
    
ro = []

def keys(k):
    global ro
    if k == "(":
        fluch()
        total.append(k)
        user.append(k)
        ro.append(k)
        show()
        return
    
    if k == ")":
        fluch()
        if not ro:
            return
        if total and total[-1] in ('+', '-', 'x', '÷'): 
            return
        total.append(k)
        user.append(k)
        show()
        ro.pop()
        return
        
    fluch()
    if total and total[-1] not in ('+', '-', 'x', '÷'):
        total.append(k)
        user.append(k)
        show()
    
def fluch():
    if data:
        x = "".join(data)
        total.append(x)
        data.clear()
        print(total)
    
def show():
    ask.delete(0, tk.END)
    ask.insert(0, "".join(str("".join(str(i)for i in user))))

def calc_flat(c):
    if not c or len(c) % 2 == 0:
        return "error"
    result = float(c[0])
    for i in range(1, len(c) - 1, 2):
        k = c[i]
        num = float(c[i + 1])
        if k == "-":
            result -= num
        elif k == "+":
            result += num
        elif k == "x":
            result *= num
        elif k == "÷":
            if num == 0:
                return "error"
            result /= num
        else:
            return "error"
    return result

def think():
    fluch()
    if not total:
        return
    while "(" in total:
        open_idx = -1
        close_idx = -1
        for i, item in enumerate(total):
            if item == "(":
                open_idx = i
            elif item == ")":
                close_idx = i
                break

        inner = total[open_idx + 1 : close_idx]
        print("inner=", inner)
        subresult = calc_flat(inner)
        if subresult == "error":
            answershow("error")
            return
        total[open_idx : close_idx + 1] = [str(subresult)]
    print("total before final =", total)
    
    if "error" in total:
        answershow("error")
    
    final = calc_flat(total)
    answershow(final)

def clear():
    user.clear()
    data.clear()
    total.clear()
    ro.clear()
    answer.delete(0, tk.END)
    show()

def answershow(num):
    answer.delete(0, tk.END)
    if isinstance(num, (int, float)):
        answer.insert(0, round(num, 4))
    else:
        answer.insert(0, str(num))
    
label = tk.Label(root, text="calculator", font = ('Arial', 10))
label.place(x=655, y=10)

answer = tk.Entry(root, width = 67)
answer.place(x=485, y=40)

ask = tk.Entry(root, width = 67)
ask.place(x=485, y=70)

background = tk.Frame(root, width = 400, height = 500, bg = background_color)
background.place(x=485, y=100)

button1 = tk.Button(root, text='1', width = 10, height = 5, command=lambda: add(1))
button1.place(x=485, y=100)

button2 = tk.Button(root, text='2', width = 10, height = 5, command=lambda: add(2))
button2.place(x=565, y=100)

button3 = tk.Button(root, text='3', width = 10, height = 5, command=lambda: add(3))
button3.place(x=645, y=100)

button4 = tk.Button(root, text='4', width = 10, height = 5, command=lambda: add(4))
button4.place(x=485, y=185)

button5 = tk.Button(root, text='5', width = 10, height = 5, command=lambda: add(5))
button5.place(x=565, y=185)

button6 = tk.Button(root, text='6', width = 10, height = 5, command=lambda: add(6))
button6.place(x=645, y=185)

button7 = tk.Button(root, text='7', width = 10, height = 5, command=lambda: add(7))
button7.place(x=485, y=270)

button8 = tk.Button(root, text='8', width = 10, height = 5, command=lambda: add(8))
button8.place(x=565, y=270)

button9 = tk.Button(root, text='9', width = 10, height = 5, command=lambda: add(9))
button9.place(x=645, y=270)

button0 = tk.Button(root, text='0', width = 10, height = 5, command=lambda: add(0))
button0.place(x=565, y=355)

daletebtn = tk.Button(root, text='-', width = 10, height = 5, command=lambda: keys("-"))
daletebtn.place(x=725, y=100)

plusbtn = tk.Button(root, text='+', width = 10, height = 5, command=lambda: keys("+"))
plusbtn.place(x=725, y=185)

multiply = tk.Button(root, text='x', width = 10, height = 5, command=lambda: keys("x"))
multiply.place(x=725, y=355)

divide = tk.Button(root, text='÷', width = 10, height = 5, command=lambda: keys("÷"))
divide.place(x=645, y=355)

dot = tk.Button(root, text='.', width = 10, height=5, command=lambda: add("."))
dot.place(x=805, y=100)

button4 = tk.Button(root, text='(', width = 10, height = 5, command=lambda: keys("("))
button4.place(x=805, y=185)

button4 = tk.Button(root, text=')', width = 10, height = 5, command=lambda: keys(")"))
button4.place(x=805, y=270)

equal = tk.Button(root, text='=', width = 10, height= 5, command=think)
equal.place(x=725, y=270)

divide = tk.Button(root, text='c', width = 10, height = 5, command=clear)
divide.place(x=485, y=355)



show() 

root.mainloop()