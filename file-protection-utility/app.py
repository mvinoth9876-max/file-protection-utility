import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

MAGIC = b"FPU1"
ITERATIONS = 600_000

def make_key(password, salt):
    if not password:
        raise ValueError("Password cannot be empty.")
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32,
                     salt=salt, iterations=ITERATIONS)
    return kdf.derive(password.encode("utf-8"))

def encrypt_file(filename, password):
    path = Path(filename)
    salt, nonce = os.urandom(16), os.urandom(12)
    ciphertext = AESGCM(make_key(password, salt)).encrypt(nonce, path.read_bytes(), None)
    output = path.with_name(path.name + ".protected")
    output.write_bytes(MAGIC + salt + nonce + ciphertext)
    return output

def decrypt_file(filename, password):
    path = Path(filename)
    blob = path.read_bytes()
    if len(blob) < 48 or not blob.startswith(MAGIC):
        raise ValueError("Invalid protected file.")
    salt, nonce, ciphertext = blob[4:20], blob[20:32], blob[32:]
    plaintext = AESGCM(make_key(password, salt)).decrypt(nonce, ciphertext, None)
    original_name = path.name[:-10] if path.name.endswith(".protected") else path.stem
    output = path.with_name(original_name + ".restored")
    output.write_bytes(plaintext)
    return output

class App:
    def __init__(self, root):
        self.root = root
        root.title("File Protection Utility")
        root.geometry("550x350")
        root.resizable(False, False)
        self.filename = None
        self.file_label = tk.StringVar(value="No file selected")
        tk.Label(root, text="FILE PROTECTION UTILITY", font=("Arial", 18, "bold")).pack(pady=(22, 8))
        tk.Label(root, text="Protect your files and restore them with your password.").pack(pady=5)
        tk.Button(root, text="Choose File", width=20, command=self.choose).pack(pady=15)
        tk.Label(root, textvariable=self.file_label, wraplength=500, fg="#334155").pack()
        tk.Label(root, text="Password (minimum 8 characters)").pack(pady=(18, 5))
        self.password = tk.Entry(root, show="*", width=36)
        self.password.pack()
        buttons = tk.Frame(root)
        buttons.pack(pady=24)
        tk.Button(buttons, text="Encrypt File", width=17, bg="#0f766e", fg="white",
                  command=self.encrypt).grid(row=0, column=0, padx=8)
        tk.Button(buttons, text="Decrypt / Restore", width=17, bg="#1d4ed8", fg="white",
                  command=self.decrypt).grid(row=0, column=1, padx=8)
        tk.Label(root, text="AES-256-GCM encryption | PBKDF2-HMAC-SHA256",
                 fg="#64748b").pack(side="bottom", pady=12)

    def choose(self):
        f = filedialog.askopenfilename()
        if f:
            self.filename = f
            self.file_label.set(f)

    def get_password(self):
        p = self.password.get()
        if len(p) < 8:
            messagebox.showwarning("Password required", "Enter a password with at least 8 characters.")
            return None
        return p

    def encrypt(self):
        if not self.filename:
            messagebox.showwarning("Choose file", "Select a file first.")
            return
        p = self.get_password()
        if p:
            try:
                out = encrypt_file(self.filename, p)
                messagebox.showinfo("Success", f"Protected file created:\n{out}")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def decrypt(self):
        if not self.filename:
            messagebox.showwarning("Choose file", "Select a .protected file first.")
            return
        p = self.get_password()
        if p:
            try:
                out = decrypt_file(self.filename, p)
                messagebox.showinfo("Success", f"Restored file created:\n{out}")
            except Exception:
                messagebox.showerror("Decryption failed",
                                     "Wrong password, damaged file, or invalid protected file.")

if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()
