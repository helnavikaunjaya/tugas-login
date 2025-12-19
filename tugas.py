import tkinter as tk
from tkinter import messagebox

def login():
    try:
        username = entry_username.get()
        password = entry_password.get()

        if not username.isalpha():
            raise ValueError("Username harus berupa huruf")
        if not password.isdigit():
            raise ValueError("Password harus berupa angka")
        if username == "hhjkk" and password == "0000":
            messagebox.showinfo("Login Berhasil", "Selamat, login berhasil!")
        else:
            messagebox.showinfo("Login Gagal", "Username atau password salah")

    except ValueError as e:
        messagebox.showwarning("Peringatan", str(e))
    except Exception:
        messagebox.showerror("Error", "Terjadi kesalahan!")

root = tk.Tk()
root.title("Form Login")
root.geometry("300x200")

tk.Label(root, text="Username").pack(pady=5)
entry_username = tk.Entry(root)
entry_username.pack()

tk.Label(root, text="Password").pack(pady=5)
entry_password = tk.Entry(root, show="•")
entry_password.pack()

tk.Button(root, text="Login", command=login).pack(pady=15)

root.mainloop()