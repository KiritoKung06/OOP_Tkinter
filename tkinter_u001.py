import tkinter as tk

class HelloApp:
    def _init_(self, root):
        self.root = root
        self.root.title("My First GUI App")
        self.root.geometry("400x250")

        label = tk.Label(root, text="Hello Tkinter !", font=("Arial", 16))
        label.pack(expand=True)

if __name__ == "_main_":
    root = tk.Tk()
    app = HelloApp(root)
    root.mainloop()


import tkinter as tk
from tkinter import simpledialog, messagebox

class NameApp:
    def _init_(self, root):
        self.root = root
        self.root.title("Name App")
        self.root.geometry("300x150")

        button = tk.Button(root,text="Enter your name", command=self.ask_name)
        button.pack(expand=True)

    def ask_name(self):
        name = simpledialog.askstring("Name", "What is your name?")
        if name:
            messagebox.showinfo("Hello" , f"Hello {name}")

if __name__ == "_main_":
    root = tk.Tk()
    app = NameApp(root)
    root.mainloop()
        