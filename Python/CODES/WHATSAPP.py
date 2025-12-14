from tkinter import *
from tkinter import ttk
import pywhatkit
import pyttsx3 as pt


a=Tk()
a.title('INSTANT WHATSAPP MESSAGE')
a.config(background="chartreuse3")
x=(a.winfo_screenwidth()/2)-(1181/2)
y=(a.winfo_screenheight()/2)-(500/2)
a.geometry(f'{1181}x{500}+{int(x)}+{int(y)}')
fcode=StringVar()
fnum=StringVar()
msg=StringVar()
H=StringVar()
M=StringVar()
code=fcode.set("Code")
hour1=H.set("Hours")
min1=M.set("Minutes")


speak=pt.init()
speak.say('Hello User. Welcome To Instant Whatsapp Messager.')
speak.runAndWait()


def send():
    code=fcode.get()
    number=fnum.get()
    m=msg.get()
    hour1=H.get()
    min1=M.get()
    if  code=='Code' or number=='' or m=='' or hour1=='Hours' or min1=='Minutes':
        S=Tk()
        S.title('INCOMPLETE FIELD')
        S.configure(background="light blue")
        x1=(a.winfo_screenwidth()/2)-(500/2)
        y1=(a.winfo_screenheight()/2)-(200/2)
        S.geometry(f'{500}x{200}+{int(x1)}+{int(y1)}')
        Label(S,text="",background='light blue').pack()
        Label(S,text="Please Fill All The Fields.",font=('arial',18),fg='Red',background='light blue').pack(anchor='center')
        Label(S,text="",background='light blue').pack()
        Button(S,text=" Ok ",font=('arial',10),command=S.destroy,width=5).pack(anchor='center')
        
    else:
        if  int(code)<0 or int(code)>999 or int(number)<1000000000 or int(number)>9999999999  or int(hour1)<0 or int(hour1)>24 or int(min1)<0 or int(min1)>=60:
            s=Tk()
            s.title('INVALID INPUT')
            s.configure(background="light blue")
            x2=(a.winfo_screenwidth()/2)-(500/2)
            y2=(a.winfo_screenheight()/2)-(200/2)
            s.geometry(f'{500}x{200}+{int(x2)}+{int(y2)}')
            Label(s,text="",background='light blue').pack()
            Label(s,text="Please Enter Valid Input.",font=('arial',18),fg='red',background='light blue').pack(anchor='center')
            Label(s,text="",background='light blue').pack()
            Button(s,text=" Ok ",font=('arial',10),command=s.destroy,width=5).pack(anchor='center')
            
        else:
            hour=int(H.get())
            min=int(M.get())
            speak1=pt.init()
            speak1.say('Respected User, Based On Your Information The Message Will Be Send At The Specified Time.')
            speak1.runAndWait()
            pywhatkit.sendwhatmsg(code+number,m,hour,min)
            H.set("Hours")
            M.set("Minutes")
            msg.set("")
            fcode.set("Code")
            fnum.set("")
            speak4=pt.init()
            speak4.say('Respected User, Your Message Has Been Send Successfully. Now You Can Send Another Message.')
            speak4.runAndWait()
            

def clear():
    speak5=pt.init()
    speak5.say('Respected User, Now You Can Send Another Message.')
    speak5.runAndWait()
    code=fcode.set("Code")
    number=fnum.set("")
    m=msg.set("")
    hour=H.set("Hours")
    min=M.set("Minutes")

def reset1():
    speak6=pt.init()
    speak6.say('Respected User, Now You Can Retype The Phone Number.')
    speak6.runAndWait()
    code=fcode.set("Code")
    number=fnum.set("")

def reset2():
    speak7=pt.init()
    speak7.say('Respected User, Now You Can Retype The Message.')
    speak7.runAndWait()
    m=msg.set("")

def reset3():
    speak8=pt.init()
    speak8.say('Respected User, Now You Can Reselect The Time.')
    speak8.runAndWait()
    hour=H.set("Hours")
    min=M.set("Minutes")


    
lbl=Label(text="Whatsapp",font=('arial',60,'bold'),fg="white",background="chartreuse3",anchor='center')
l=Label(background="chartreuse3",anchor='center')
lbl1=Label(text='Please Login To Whatsapp Web Before Using The Progarm..                                                                                      ',font=('arial',10,'bold'),fg='white',background='brown',anchor='n')
lbls=Label(background="chartreuse3",anchor='center')

ph=Label(a,text="Enter Phone Number :",font=('arial',19),fg='white',background='chartreuse3')
code1=ttk.Combobox(a,textvariable=fcode,width=8,font=('arial',11))
code1['values']=["+61","+55","+1","+33","+91","+852","+81","+44","+66","+41"]
phone=Entry(a,text=fnum,font=('arial',11))
b1=Button(text='Reset Phone Number',font=('arial',10),fg='black',background='yellow',command=reset1)

message=Label(text='Enter Message : ',font=('arial',19),background='chartreuse3',fg='white')
text=Entry(text=msg,font=('arial',11))
b2=Button(text='Reset Message',font=('arial',10),fg='black',background='yellow',command=reset2)

time=Label(text='Select Hours And Minutes: ',font=('arial',19),background='chartreuse3',fg='white',anchor='w')
h1=ttk.Combobox(a,textvariable=H,width=8,font=('arial',11))
h1['values']=["0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23"]
min1=ttk.Combobox(a,textvariable=M,width=8,font=('arial',11))
min1['values']=["0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","43","44","45","46","47","48","49","50","51","52","53","54","55","56","57","58","59"]
b3=Button(text='Reset Time',font=('arial',10),fg='black',background='yellow',command=reset3)

lbls5=Label(background="chartreuse3")
btn=Button(text='Send',font=('arial',10),fg='white',background='blue',command=send,width=7)
btn1=Button(text='Clear',font=('arial',10),fg='white',background='blue',command=clear,width=7)
exit=Button(text='Exit',font=('arial',10),fg='white',background='orange',command=a.destroy,width=7)


lbl.grid(row=0,column=0,columnspan=5,rowspan=4)
l.grid(row=4,column=0)
lbl1.grid(row=5,column=0,columnspan=10,sticky='w,e')
lbls.grid(row=6,column=0)

ph.grid(row = 7,column= 0,padx=10,sticky='w')
code1.grid(row = 7, column = 1,padx=30,sticky='e')
phone.grid(row = 7, column = 2)
b1.grid(row = 7, column = 3,padx=30,sticky='w,e')

message.grid(row=11,column=0,padx=10,sticky='w')
text.grid(row=11,column=2)
b2.grid(row = 11, column = 3,padx=30,sticky='w,e')

time.grid(row=13,column=0,padx=10,sticky='w')
h1.grid(row=13,column=1,padx=30,sticky='e')
min1.grid(row=13,column=2,padx=30,sticky='w')
b3.grid(row = 13, column = 3,padx=30,sticky='w,e')

lbls5.grid(row=17,column=3)
btn.grid(row=18,column=1)

btn1.grid(row=18,column=2)
exit.grid(row=19,column=3,sticky='e',pady=3,padx=2)


a.mainloop()


speak10=pt.init()
speak10.say('Thank You For Using The Program.')
speak10.runAndWait()
