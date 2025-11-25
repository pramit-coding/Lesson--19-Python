from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title('Denomincation-Calculator')
root.configure(bg='grey')
root.geometry('650x400')

upload = Image.open("image.png")
upload = upload.resize((300,300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg = 'dark grey')
label.place(x=180, y=20 )

label1 = Label(root,
               text="This is Denomination Calculator App",
               bg= 'light blue')
label1.place(relx = 0.5, y=340, anchor=CENTER)

def msg():
    MsgBox = messagebox.showinfo(
        "Confirmation", "You sure you want to start the Denomination Calculator?")
    if MsgBox == 'ok':
        topwin()

button1 = Button(root, text = "Click Me!",
                 command=msg,
                 bg= 'light grey',
                 fg = 'white')
button1.place(x=260, y=360)

def topwin():
    top=Toplevel()
    top.title("Denomination Calculator!")
    top.configure(bg='grey')
    top.geometry("600x350+50+50")


    label = Label(top, text="Enter total deposit", bg= 'light blue')
    entry=Entry(top)
    lbl = Label(top, text="Notes for the deposit", bg= 'light blue')

    l1 = Label(top, text="500")
    l2 = Label(top, text = "100")
    l3 = Label(top, text = "50")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculator():
        try:
            global deposit
            amount = int(entry.get())
            note500 = amount // 500
            amount %=500
            note100 = amount // 100
            amount %=100
            note50 = amount // 50
            
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)

            t1.insert(END, str(note500))
            t2.insert(END, str(note100))
            t3.insert(END, str(note50))


        except ValueError:
            messagebox.showerror("Error", "Enter a valid No.")

    btn = Button(top, bg='blue', fg='light blue', text = 'Calculate', command=calculator)

    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y= 120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y =200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

root.mainloop()
            
        






