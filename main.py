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
    
def keys(k):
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
    
def think():
    fluch()
    if not total:
        return
    result = float(total[0])
    for i in range(1, len(total) -1, 2):
        k = total[i]
        num = float(total[i + 1])
        if k == "-": 
            result = result - num
        elif k == "+":
            result = result + num
        elif k == "x":
            result = result * num
        elif k == "÷":
            if result == 0:
                answershow("error")
                return
            result = result / num
        else:
            return
    answershow(result)

def clear():
    user.clear()
    data.clear()
    total.clear()
    answer.delete(0, tk.END)
    show()

def answershow(num):
    answer.delete(0, tk.END)
    answer.insert(0, round(num, 4))
    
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

equal = tk.Button(root, text='=', width = 10, height= 5, command=think)
equal.place(x=725, y=270)

divide = tk.Button(root, text='c', width = 10, height = 5, command=clear)
divide.place(x=485, y=355)



show() 

root.mainloop()
