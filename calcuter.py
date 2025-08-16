import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
root = tk.Tk()
root.title('Denomation Counter')
root.configure(bg='light blue')
root.geometry('650x4000')

uplode = Image.open("app_img.jpg")
uplode = uplode.resize((300,300))
image = ImageTk.photoImage(uplode)
label = tk.Label(root, image=image, bg='light blue')
label.place(x=180, y=20)

label1 = tk.Label(root,
                  text="Hey User! Welcome to Denomation Counter Application.",
                  bg='light blue')
label1.place(relx=0.5, y=340, anchor="center")

def msg():
    MsgBox = messagebox.showinfo("Alert", "Do you want to calculate the denmoation count?")
    if MsgBox =='ok':
        topwin()

def topwin():
    top = tk.Toplevel()
    top.title("Denomation Counter")
    top.configure(bg='light grey')
    top.geometry("600x350+50+50")

    label = tk.Label(top, text="Eter total amount", bg='light grey')
    entry = tk.Entry(top)
    lbl = tk.Label(top, text="Here are numbers or notes for each denomation", bg='light grey')

    l1 = tk.Label(top, text="2000", bg="light grey")
    l2 = tk.Label(top, text="500", bg="light grey")
    l3 = tk.Label(top, text="100", bg="light grey")

    t1 = tk.Entry(top)
    t2 = tk.Entry(top)
    t3 = tk.Entry(top)

    def calculator():
        amount = int(entry.get())
        note2000 = amount // 2000
        amount %= 2000
        note500 = amount // 500
        amount %= 500
        note100 = amount // 100

        t1.delete(0, tk.END)
        t2.delete(0, tk.END)
        t3.delete(0, tk.END)

            # Insert new values
        t1.insert(tk.END, str(note2000))
        t2.insert(tk.END, str(note500))
        t3.insert(tk.END, str(note100))
        except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

    btn = tk.Button(top, text='Calculate', command=calculator, bg='brown', fg='white')

    # Centering Widgets in the Top Window
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()


# Adding Button to the main window
button1 = tk.Button(root,
                    text="Let's get started!",
                    command=msg,
                    bg='brown',
                    fg='white')
button1.place(x=260, y=360)

root.mainloop()
