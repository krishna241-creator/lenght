from tkinter import *

def convert():
    m = float(entry.get())
    cm = m * 100
    result.config(text="Length in cm: " + str(cm))

root = Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="#e6f7ff")

Label(root, text="Enter length in meters", bg="#e6f7ff").pack(pady=20)

entry = Entry(root)
entry.pack(pady=10)

Button(root, text="Convert to cm", command=convert, bg="#66ccff").pack(pady=10)

result = Label(root, text="", bg="#e6f7ff")
result.pack(pady=20)

root.mainloop()