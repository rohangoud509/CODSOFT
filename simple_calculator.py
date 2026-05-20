import tkinter as tk
from tkinter import ttk

def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        operation = operation_var.get()

        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                result_label.config(text="Error! Division by zero")
                return
            result = num1 / num2
        else:
            result_label.config(text="Invalid operation")
            return

        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Error! Invalid input")

def clear():
    entry_num1.delete(0, tk.END)
    entry_num2.delete(0, tk.END)
    result_label.config(text="")

def exit_app():
    root.destroy()

# Create the main window
root = tk.Tk()
root.title("Simple Calculator")

# Input for first number
tk.Label(root, text="Enter first number:").pack(pady=5)
entry_num1 = tk.Entry(root, width=20)
entry_num1.pack(pady=5)

# Input for second number
tk.Label(root, text="Enter second number:").pack(pady=5)
entry_num2 = tk.Entry(root, width=20)
entry_num2.pack(pady=5)

# Dropdown for operations
operation_var = tk.StringVar()
operation_var.set('+')  # default operation
tk.Label(root, text="Select operation:").pack(pady=5)
operation_menu = ttk.Combobox(root, textvariable=operation_var, values=['+', '-', '*', '/'])
operation_menu.pack(pady=5)

# Calculate button
calc_button = tk.Button(root, text="Calculate", command=calculate, bg="lightblue", fg="black", width=12, height=2)
calc_button.pack(pady=10)

# Reset button
reset_button = tk.Button(root, text="Reset", command=clear, bg="orange", fg="black", width=12, height=2)
reset_button.pack(pady=5)

# Exit button
exit_button = tk.Button(root, text="Exit", command=exit_app, bg="red", fg="white", width=12, height=2)
exit_button.pack(pady=5)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

# Run the GUI loop
root.mainloop()