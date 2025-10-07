import tkinter as tk

def click(event):
    global expr
    expr += event.widget.cget("text")
    input_var.set(expr)

def clear():
    global expr
    expr = ""
    input_var.set("")

def calculate():
    global expr
    try:
        result = eval(expr)
        input_var.set(result)
        expr = str(result)
    except:
        input_var.set("Error")
        expr = ""

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

expr = ""
input_var = tk.StringVar()

# Entry box
entry = tk.Entry(root, textvar=input_var, font=("Arial", 20), justify="right")
entry.pack(fill="both", ipadx=8, pady=10)

# Buttons
btns = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

for row in btns:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn_text in row:
        btn = tk.Button(frame, text=btn_text, font=("Arial", 18), height=2, width=5)
        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)
        if btn_text == "C":
            btn.config(command=clear)
        elif btn_text == "=":
            btn.config(command=calculate)
        else:
            btn.bind("<Button-1>", click)

root.mainloop()