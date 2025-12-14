print("CLOCK")
print()
fon=input("Enter Font: ")
siz=int(input("Enter Font Size: "))
back=input("Enter Background Colour: ")
fore=input("Enter Foreground Colour: ")
aling=input("Enter The Alignment In Which You Want The Clock: ")

from tkinter import *
from tkinter.ttk import *

from time import strftime

root=Tk()
root.title("Clock")

def time():
    string=strftime('%H:%M:%S:%p')
    label.config(text=string)
    label.after(1000,time)

label=Label(root,font=(fon,siz),background=back,foreground=fore)
label.pack(anchor=aling)

print("Your Clock Is Ready..")

time()
