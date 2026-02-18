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

        self.result_label = tk.Label(root, text="Result: ")
        self.result_label.grid(row=4, column=0, columnspan=2)

     def get_values(self):
        try:
            a = float(self.num1.get())
            b = float(self.num2.get())
            return a, b
        except:
            self.result_label.config(text="Result: Invalid input")
            return None, None
        
    def add(self):
        a, b = self.get_values()
        if a is not None:
            self.result_label.config(text=f"Result: {a + b}")

    def sub(self):
        a, b = self.get_values()
        if a is not None:
            self.result_label.config(text=f"Result: {a - b}")

    def mul(self):
        a, b = self.get_values()
        if a is not None:
            self.result_label.config(text=f"Result: {a * b}")

    def div(self):
        a, b = self.get_values()
        if a is not None:
            if b == 0:
                self.result_label.config(text="Result: Cannot divide by 0")
            else:
                self.result_label.config(text=f"Result: {a / b}")

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()