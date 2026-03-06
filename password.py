import random
from tkinter import *
from tkinter import messagebox
import sqlite3

# database setup
with sqlite3.connect("users.db") as db:
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users(Username TEXT NOT NULL, GeneratedPassword TEXT NOT NULL)")
    db.commit()


class GUI():
    def __init__(self, master):
        self.master = master
        self.n_username = StringVar()
        self.n_generatedpassword = StringVar()
        self.n_passwordlen = IntVar()

        master.title('Password Generator')
        master.geometry('660x500')
        master.config(bg='#FF8000')
        master.resizable(False, False)

        Label(master, text=":PASSWORD GENERATOR:", fg='darkblue',
              bg='#FF8000', font=('Arial', 20, 'bold', 'underline')).grid(row=0, column=1)

        Label(master, text="Enter User Name:", font=('Times', 15, 'bold'),
              bg='#FF8000', fg='darkblue').grid(row=4, column=0)

        self.textfield = Entry(master, textvariable=self.n_username,
                               font=('Times', 15), bd=6, relief='ridge')
        self.textfield.grid(row=4, column=1)
        self.textfield.focus_set()

        Label(master, text="Enter Password Length:", font=('Times', 15, 'bold'),
              bg='#FF8000', fg='darkblue').grid(row=6, column=0)

        self.length_textfield = Entry(master, textvariable=self.n_passwordlen,
                                      font=('Times', 15), bd=6, relief='ridge')
        self.length_textfield.grid(row=6, column=1)

        Label(master, text="Generated Password:", font=('Times', 15, 'bold'),
              bg='#FF8000', fg='darkblue').grid(row=8, column=0)

        self.generated_password_textfield = Entry(master,
                                                  textvariable=self.n_generatedpassword,
                                                  font=('Times', 15),
                                                  bd=6,
                                                  relief='ridge',
                                                  fg='#DC143C')
        self.generated_password_textfield.grid(row=8, column=1)

        Button(master, text="GENERATE PASSWORD",
               font=('Verdana', 15, 'bold'),
               fg='#68228B', bg='#BCEE68',
               command=self.generate_pass).grid(row=11, column=1)

        Button(master, text="ACCEPT",
               font=('Helvetica', 15, 'bold', 'italic'),
               fg='#458B00', bg='#FFFAF0',
               command=self.accept_fields).grid(row=13, column=1)

        Button(master, text="RESET",
               font=('Helvetica', 15, 'bold', 'italic'),
               fg='#458B00', bg='#FFFAF0',
               command=self.reset_fields).grid(row=15, column=1)

    def generate_pass(self):
        upper = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        lower = list("abcdefghijklmnopqrstuvwxyz")
        chars = list("@#%&()?!")
        numbers = list("1234567890")

        name = self.textfield.get()
        leng = self.length_textfield.get()

        if name == "":
            messagebox.showerror("Error", "Name cannot be empty")
            return

        if not name.isalpha():
            messagebox.showerror("Error", "Name must contain only letters")
            return

        try:
            length = int(leng)
        except:
            messagebox.showerror("Error", "Password length must be a number")
            return

        if length < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters long")
            return

        self.generated_password_textfield.delete(0, END)

        u = random.randint(1, length-3)
        l = random.randint(1, length-2-u)
        c = random.randint(1, length-1-u-l)
        n = length-u-l-c

        password = random.sample(upper, u) + \
                   random.sample(lower, l) + \
                   random.sample(chars, c) + \
                   random.sample(numbers, n)

        random.shuffle(password)
        gen_passwd = "".join(password)

        self.generated_password_textfield.insert(0, gen_passwd)
        self.n_generatedpassword.set(gen_passwd)

    def accept_fields(self):
        with sqlite3.connect("users.db") as db:
            cursor = db.cursor()

            find_user = ("SELECT * FROM users WHERE Username=?")
            cursor.execute(find_user, [self.n_username.get()])

            if cursor.fetchall():
                messagebox.showerror("Error", "This username already exists!")
            else:
                cursor.execute(
                    "INSERT INTO users(Username, GeneratedPassword) VALUES(?, ?)",
                    (self.n_username.get(), self.n_generatedpassword.get())
                )
                db.commit()
                messagebox.showinfo("Success", "Password generated successfully")

    def reset_fields(self):
        self.textfield.delete(0, END)
        self.length_textfield.delete(0, END)
        self.generated_password_textfield.delete(0, END)


if __name__ == '__main__':
    root = Tk()
    pass_gen = GUI(root)
    root.mainloop()