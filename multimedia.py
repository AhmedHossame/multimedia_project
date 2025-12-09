#----------------------------AHMED HOSSAM BAKR----------------------------#
from tkinter import *

root = Tk()
root.geometry("500x500")

mybutton1 = Button(root, text="Button1")
mybutton1.place(x=200, y=50)

mybutton2 = Button(root, text="Button2")
mybutton2.place(x=200, y=100)

mybutton3 = Button(root, text="Button3")
mybutton3.place(relx=0.5, rely=0.5)

mybutton4 = Button(root, text="Button4")
mybutton4.place(relx=1, anchor="ne", width=100, height=50)

mybutton5 = Button(root, text="Button5")
mybutton5.place(relwidth=0.5, relheight=0.5)


root.mainloop()


from tkinter import *

root = Tk()
root.geometry("400x200")


button1 = Button(root, text="Button 1")
button1.grid(row=0, column=0)


button2 = Button(root, text="Button 2")
button2.grid(row=0, column=1)

button3 = Button(root, text="Button 3")
button3.grid(row=1, column=0)

button4 = Button(root, text="Button 4")
button4.grid(row=1, column=1)

button5 = Button(root, text="Button 5")
button5.grid(row=2, column=0, columnspan=2)

button6 = Button(root, text="Button 6")
button6.grid(row=0, column=2, rowspan=2)

root.mainloop()

# ##############################################
from tkinter import *

root = Tk()
root.geometry("400x200")

button1 = Button(root, text="Button 1")
button1.grid(row=0, column=0, padx=10, pady=10)

button2 = Button(root, text="Button 2")
button2.grid(row=0, column=1, padx=10, pady=10)

button3 = Button(root, text="Button 3")
button3.grid(row=1, column=0, padx=10, pady=10)

button4 = Button(root, text="Button 4")
button4.grid(row=1, column=1, padx=10, pady=10)

button5 = Button(root, text="Button 5")
button5.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

button6 = Button(root, text="Button 6")
button6.grid(row=3, column=0, columnspan=2, padx=10, pady=10, ipadx=10, sticky="we")

root.mainloop()
# ###############################################

from tkinter import *

root = Tk()
mybutton = Button(root, text="my button", fg="black", bg="pink")
mybutton.pack()

mylabel = Label(root, text="my label")
mylabel.pack()
mylabel.config(bg="yellow")

myentry = Entry(root, width=20)
myentry.pack()

mytext = Text(root, width=20, height=10)
mytext.pack()

mygroup = StringVar()

myoption1 = Radiobutton(root, text="check me 1", variable=mygroup, value="check1")
myoption1.pack()
myoption2 = Radiobutton(root, text="check me 2", variable=mygroup, value="check2")
myoption2.pack()


mycheckbutton = Checkbutton(root, text="check me")
mycheckbutton.pack()

myoptions = Listbox(root)
myoptions.pack()


myoptions.insert(1, "Html")
myoptions.insert(2, "Css")
myoptions.insert(3, "JS")

root.mainloop()
# ############################################################

from tkinter import *
from PIL import ImageTk, Image  # pyright: ignore[reportMissingImports]

root = Tk()
root.title("نافذة بالصورة")

img = Image.open(
r"C:\Users\Elalamia\Pictures\1e5c008e-12e5-4c60-9e52-4cc1c12f9376.jpg"
)  # ضع مسار صورتك
img = img.resize((300, 200))  # تغيير الحجم (اختياري)
photo = ImageTk.PhotoImage(img)

# إضافة الصورة للواجهة
label = Label(root, image=photo)
label.pack()

root.mainloop()
