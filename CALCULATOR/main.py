import tkinter as tk

calculation = ""

# ---------------- LOGIC ---------------- #

def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)
    text_result.delete(1.0, "end")
    text_result.insert(1.0, calculation)

def evaluate_calculation():
    global calculation
    try:
        calculation = str(eval(calculation))
        text_result.delete(1.0, "end")
        text_result.insert(1.0, calculation)
    except Exception:
        clear_calculation()
        text_result.insert(1.0, "Error")

def clear_calculation():
    global calculation
    calculation = ""
    text_result.delete(1.0, "end")
    text_result.insert(1.0, "0")


# ---------------- ROOT SETUP ---------------- #

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x275")
root.minsize(300, 275)

#  MAKE GRID RESPONSIVE
for i in range(6):  # rows
    root.grid_rowconfigure(i, weight=1)

for i in range(5):  # columns
    root.grid_columnconfigure(i, weight=1)


# ---------------- DISPLAY ---------------- #

text_result = tk.Text(root, height=2, width=16, font=("Arial", 24))
text_result.grid(row=0, column=1, columnspan=4,
                 sticky="nsew", padx=5, pady=5)
text_result.insert(1.0, "0")


# ---------------- BUTTONS ---------------- #

# -------- Row 1 --------
tk.Button(root, text="7", font=("Arial", 18),
          command=lambda: add_to_calculation(7)
).grid(row=1, column=1, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="8", font=("Arial", 18),
          command=lambda: add_to_calculation(8)
).grid(row=1, column=2, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="9", font=("Arial", 18),
          command=lambda: add_to_calculation(9)
).grid(row=1, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="/", font=("Arial", 18),
          command=lambda: add_to_calculation("/")
).grid(row=1, column=4, sticky="nsew", padx=5, pady=5)


# -------- Row 2 --------
tk.Button(root, text="4", font=("Arial", 18),
          command=lambda: add_to_calculation(4)
).grid(row=2, column=1, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="5", font=("Arial", 18),
          command=lambda: add_to_calculation(5)
).grid(row=2, column=2, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="6", font=("Arial", 18),
          command=lambda: add_to_calculation(6)
).grid(row=2, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="*", font=("Arial", 18),
          command=lambda: add_to_calculation("*")
).grid(row=2, column=4, sticky="nsew", padx=5, pady=5)


# -------- Row 3 --------
tk.Button(root, text="1", font=("Arial", 18),
          command=lambda: add_to_calculation(1)
).grid(row=3, column=1, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="2", font=("Arial", 18),
          command=lambda: add_to_calculation(2)
).grid(row=3, column=2, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="3", font=("Arial", 18),
          command=lambda: add_to_calculation(3)
).grid(row=3, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="-", font=("Arial", 18),
          command=lambda: add_to_calculation("-")
).grid(row=3, column=4, sticky="nsew", padx=5, pady=5)


# -------- Row 4 --------
tk.Button(root, text="0", font=("Arial", 18),
          command=lambda: add_to_calculation(0)
).grid(row=4, column=1, sticky="nsew", padx=5, pady=5)

tk.Button(root, text=".", font=("Arial", 18),
          command=lambda: add_to_calculation(".")
).grid(row=4, column=2, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="=", font=("Arial", 18),
          command=evaluate_calculation
).grid(row=4, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(root, text="+", font=("Arial", 18),
          command=lambda: add_to_calculation("+")
).grid(row=4, column=4, sticky="nsew", padx=5, pady=5)


# -------- Clear Button --------
tk.Button(root, text="C", font=("Arial", 18),
          command=clear_calculation
).grid(row=5, column=1, columnspan=4,
       sticky="nsew", padx=5, pady=5)


# ---------------- RUN APP ---------------- #

root.mainloop()