import sqlite3
import base64
from tkinter import *
from tkinter import messagebox
                                                                        
conn = sqlite3.connect("passwords.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS passwords (
    id INTEGER PRIMARY KEY,
    website TEXT,
    username TEXT,
    password TEXT
)
""")
conn.commit()

def encrypt_password(p):
    return base64.b64encode(p.encode()).decode()

def decrypt_password(p):
    return base64.b64decode(p.encode()).decode()

def save_password():
    w = website.get()
    u = username.get()
    p = password.get()

    if w == "" or u == "" or p == "":
        messagebox.showwarning("Warning", "All fields required")
        return

    enc_pass = encrypt_password(p)

    cursor.execute(
        "INSERT INTO passwords (website, username, password) VALUES (?,?,?)",
        (w, u, enc_pass)
    )
    conn.commit()

    messagebox.showinfo("Success", "Saved Successfully")

def search_password():
    w = website.get()

    cursor.execute("SELECT * FROM passwords WHERE website=?", (w,))
    result = cursor.fetchone()

    if result:
        dec_pass = decrypt_password(result[3])
        messagebox.showinfo("Result", f"Username: {result[2]}\nPassword: {dec_pass}")
    else:
        messagebox.showerror("Error", "Not Found")


def update_password():
    w = website.get()
    new_pass = password.get()

    enc_pass = encrypt_password(new_pass)

    cursor.execute("UPDATE passwords SET password=? WHERE website=?", (enc_pass, w))
    conn.commit()

    messagebox.showinfo("Updated", "Password Updated")


def delete_password():
    w = website.get()

    cursor.execute("DELETE FROM passwords WHERE website=?", (w,))
    conn.commit()

    messagebox.showinfo("Deleted", "Record Deleted")

root = Tk()
root.title("Password Manager")
root.geometry("350x300")

Label(root, text="Website").pack()
website = Entry(root, width=30)
website.pack()

Label(root, text="Username").pack()
username = Entry(root, width=30)
username.pack()

Label(root, text="Password").pack()
password = Entry(root, width=30)
password.pack()

Button(root, text="Save", command=save_password).pack(pady=5)
Button(root, text="Search", command=search_password).pack(pady=5)
Button(root, text="Update", command=update_password).pack(pady=5)
Button(root, text="Delete", command=delete_password).pack(pady=5)

root.mainloop()