import tkinter as tk

class Calculator:
    def _init_(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x200")

        tk.Label(root, text="Number 1").grid(row=0, column=0)
        tk.Label(root, text="Number 2").grid(row=1, column=0)

        self.num1= tk.Entry(root)
        self.num2= tk.Entry(root)

        self.num1.grid(row=0, column=1)
        self.num2.grid(row=1, column=1)

        tk.Button(root, text="+",command=self.add).grid(row=2, column=0)
        tk.Button(root, text="-",command=self.sub).grid(row=2, column=1)
        tk.Button(root, text="*",command=self.mul).grid(row=3, column=0)
        tk.Button(root, text="/",command=self.div).grid(row=3, column=1)