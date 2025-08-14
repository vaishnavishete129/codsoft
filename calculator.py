import tkinter as tk
from tkinter import messagebox, PhotoImage


def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror(" Error", "Cannot divide by zero.")
                return
            result = num1 / num2
        else:
            messagebox.showerror(" Error", "Select a valid operation.")
            return

        result_label.config(text=f" Result: {result}")

    except ValueError:
        messagebox.showerror(" Error", "Please enter valid numbers.")


window = tk.Tk()
window.title("Calculator")
window.geometry("400x450")
window.configure(bg="#fce4ec")  


tk.Label(
    window,
    text="Calculator",
    font=("Comic Sans MS", 16, "bold"),
    bg="#fce4ec",
    fg="#880e4f"
).pack(pady=15)


tk.Label(window, text="Enter first number:", font=("Verdana", 12), bg="#fce4ec").pack()
entry1 = tk.Entry(window, font=("Verdana", 14), width=15, justify='center')
entry1.pack(pady=5)


tk.Label(window, text="Enter second number:", font=("Verdana", 12), bg="#fce4ec").pack()
entry2 = tk.Entry(window, font=("Verdana", 14), width=15, justify='center')
entry2.pack(pady=5)


tk.Label(window, text="Choose operation:", font=("Verdana", 12), bg="#fce4ec").pack()
operation_var = tk.StringVar(window)
operation_var.set("+")  
operation_menu = tk.OptionMenu(window, operation_var, "+", "-", "*", "/")
operation_menu.config(font=("Verdana", 12), bg="#ff80ab", fg="white", width=10)
operation_menu.pack(pady=5)


calculate_button = tk.Button(
    window,
    text="Calculate",
    command=calculate,
    font=("Verdana", 12, "bold"),
    bg="#c2185b",
    fg="white",
    activebackground="#f8bbd0",
    padx=15,
    pady=5
)
calculate_button.pack(pady=20)


result_label = tk.Label(window, text=" Result: ", font=("Comic Sans MS", 14), bg="#fce4ec", fg="#4a148c")
result_label.pack(pady=10)


tk.Label(
    window,
    text="Made by Palak",
    font=("Arial", 10, "italic"),
    bg="#fce4ec",
    fg="#ad1457"
).pack(side="bottom", pady=5)


window.mainloop()