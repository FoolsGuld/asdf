from tkinter import Tk
from tkinter.ttk import Button, Label, Entry
import tkinter.font as tkFont
import math
import time

integer1 = 0
integer2 = 0
gcf=0
startTime=0

def calculate():
    global integer1,integer2,gcf,gcfLabel,startTime
    startTime=time.time()
    integer1 = float(input1.get())
    integer2 = float(input2.get())
    num1factors = []
    num2factors = []
    gcf = 1

    for i in range(math.ceil(integer1/2)):
        if i != 0:
            if integer1 / i == round(integer1 / i):
                num1factors.append(i)
                num1factors.append(integer1/i)

    for i in range(math.ceil(integer2/2)):
        if i != 0:
            if integer2 / i == round(integer2/i):
                num2factors.append(i)
                num2factors.append(integer2/i)

    for i in range(len(num1factors)):
        for j in range(len(num2factors)):
            if num1factors[i] == num2factors[j] and (num1factors[i] > gcf):
                gcf = num1factors[i]
    gcfLabel["text"] = f"GCF: {gcf}"
    print(f"Time to calculate: {round((time.time()-startTime)*1000)/1000} seconds.")

root = Tk() 
root.iconbitmap("icon1.ico")

root.title("GCF Calculator 5000")
root.geometry("500x500")
#root.state("zoomed")


defaultFont = tkFont.nametofont("TkDefaultFont")
defaultFont.configure(family="MS Gothic",size=19)
font1 = tkFont.Font(family="MS Gothic",size=15,weight="bold")

label = Label(root,text="Enter 2 Integers:")
label.pack()

input1,input2 = Entry(root),Entry(root)
input1.pack(pady=5)
input2.pack(pady=5)

calcBtn = Button(root,text="CALCULATE",command=calculate)
calcBtn.pack()


gcfLabel = Label(root,text="GCF:",font=font1)
gcfLabel.pack(pady=5)

root.mainloop()