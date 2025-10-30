import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
#encryption algorithms

def caesar(text, shift):
    encrypted = ""
    for char in text:
        if char.isupper():
            new_char = (ord(char) - 65 + shift) % 26 + 65
            encrypted += chr(new_char)
        elif char.islower():
            new_char = (ord(char) - 97 + shift) % 26 + 97
            encrypted += chr(new_char)
        else:
            encrypted += char  # keep the symbols
    return encrypted

def vigenere(text, key):
    encrypted = ""
    key = key.lower()
    key_index = 0
    for char in text:
        if char.isalpha():
            k = ord(key[key_index % len(key)]) - 97
            if char.isupper():
                encrypted += chr((ord(char) - 65 + k) % 26 + 65)
            else:
                encrypted += chr((ord(char) - 97 + k) % 26 + 97)
            key_index += 1
        else:
            encrypted += char
    return encrypted

def railfence(text, rails):
    fence = [[] for _ in range(rails)]
    row = 0
    down = True
    for c in text:
        fence[row].append(c)
        if row == 0:
            down = True
        elif row == rails - 1:
            down = False
        if down:
            row += 1
        else:
            row -= 1
    result = ""
    for r in fence:
        result += "".join(r)
    return result

#gui functions
def encrypt_button():
    text = input_box.get("1.0", tk.END).strip()
    algorithm = algo_choice.get()
    key = key_box.get().strip()

    if text == "":
        messagebox.showwarning("Error", "Please type some text")
        return

    if algorithm == "Caesar":
        try:
            shift = int(key)
            result = caesar(text, shift)
        except:
            messagebox.showerror("Error", "Shift must be a number")
            return
    elif algorithm == "Vigenère":
        if not key.isalpha():
            messagebox.showerror("Error", "Key must be letters")
            return
        result = vigenere(text, key)
    elif algorithm == "Railfence":
        try:
            rails = int(key)
            if rails < 2:
                messagebox.showerror("Error", "Rails must be at least 2")
                return
            result = railfence(text, rails)
        except:
            messagebox.showerror("Error", "Rails must be a number")
            return
    else:
        messagebox.showerror("Error", "Please select one algorithm")
        return

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    output_box.config(state="disabled")

#gui setup
root = tk.Tk()
root.title("Password Encryption GUI")
root.geometry("900x800")

#inputs
tk.Label(root, text="Password goes here:").pack(pady=5)
input_box = tk.Text(root, height=5, width=45)
input_box.pack(pady=5)

#selection for the algorithms
tk.Label(root, text="Choose Encryption Algorithm:").pack(pady=5)
algo_choice = tk.StringVar()
algo_dropdown = ttk.Combobox(root, textvariable=algo_choice, state="readonly")
algo_dropdown["values"] = ("Caesar", "Vigenère", "Railfence")
algo_dropdown.pack(pady=5)

#key input
tk.Label(root, text="Enter Key (number / word / rails):").pack(pady=5)
key_box = tk.Entry(root)
key_box.pack(pady=5)

#encyrpt button
tk.Button(root, text="Encrypt", command=encrypt_button).pack(pady=10)

#output
tk.Label(root, text="Encrypted Password:").pack(pady=5)
output_box = tk.Text(root, height=5, width=45, state="disabled")
output_box.pack(pady=5)

root.mainloop()
