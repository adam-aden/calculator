data = []
seted = []

def getinput(num):
    data.append(str(num))
    brick = "".join(data)
    seted.append(brick)
    
    
def think():
    print("q = quit")
    while True:
        num = input('enter num')
        getinput(num)
        print(seted)
        if num == "+":
            seted.pop(0)
            seted.append("+")
            print(seted)
            num = input('enter num')
            getinput(num)
            seted.pop(0)
            print(seted)
        else:
            seted.pop(0)
            continue
    
def show():
    print(data)
    
think()