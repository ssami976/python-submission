import tkinter as tk

# ---------------- Window ----------------
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("500x600")
root.resizable(False, False)

expression = ""
is_dark = False

# ---------------- Themes ----------------
light = {
    "bg": "#ffffff",
    "fg": "#000000",
    "entry_bg": "#ffffff",
    "entry_fg": "#000000",
    "button_bg": "#f0f0f0",
    "button_fg": "#000000",
    "history_bg": "#ffffff",
    "history_fg": "#000000"
}

dark = {
    "bg": "#202124",
    "fg": "#ffffff",
    "entry_bg": "#303134",
    "entry_fg": "#ffffff",
    "button_bg": "#3c4043",
    "button_fg": "#ffffff",
    "history_bg": "#303134",
    "history_fg": "#ffffff"
}

buttons = []

# ---------------- Functions ----------------
def press(value):
    global expression
    expression += str(value)
    equation.set(expression)


def clear():
    global expression
    expression = ""
    equation.set("")


def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)


def equal():
    global expression

    try:
        result = str(eval(expression))

        history.insert(
            tk.END,
            f"{expression} = {result}"
        )

        equation.set(result)
        expression = result

    except:
        equation.set("Error")
        expression = ""


def clear_history():
    history.delete(0, tk.END)


def toggle_theme():
    global is_dark

    is_dark = not is_dark

    theme = dark if is_dark else light

    root.configure(bg=theme["bg"])

    entry.configure(
        bg=theme["entry_bg"],
        fg=theme["entry_fg"],
        insertbackground=theme["entry_fg"]
    )

    history.configure(
        bg=theme["history_bg"],
        fg=theme["history_fg"]
    )

    history_label.configure(
        bg=theme["bg"],
        fg=theme["fg"]
    )

    for btn in buttons:
        btn.configure(
            bg=theme["button_bg"],
            fg=theme["button_fg"],
            activebackground=theme["button_bg"]
        )

    toggle_btn.configure(
        text="☀ Light Mode" if is_dark else "🌙 Dark Mode"
    )

# ---------------- Display ----------------
equation = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=equation,
    font=("Arial", 24),
    justify="right",
    bd=8
)

entry.grid(row=0, column=0, columnspan=4,
           padx=10, pady=10,
           ipadx=10, ipady=15)

# ---------------- Calculator Buttons ----------------
button_data = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
]

for text,row,col in button_data:

    if text == "=":
        command = equal
        color = "#90EE90"
    else:
        command = lambda t=text: press(t)
        color = "#f0f0f0"

    btn = tk.Button(
        root,
        text=text,
        width=8,
        height=3,
        font=("Arial",12),
        bg=color,
        command=command
    )

    btn.grid(row=row,column=col,padx=5,pady=5)

    buttons.append(btn)

# ---------------- Clear ----------------
clear_btn = tk.Button(
    root,
    text="C",
    width=17,
    height=2,
    bg="#ff6666",
    font=("Arial",12),
    command=clear
)

clear_btn.grid(row=5,column=0,columnspan=2,padx=5,pady=5)

buttons.append(clear_btn)

# ---------------- Backspace ----------------
back_btn = tk.Button(
    root,
    text="⌫",
    width=17,
    height=2,
    bg="#ffcc66",
    font=("Arial",12),
    command=backspace
)

back_btn.grid(row=5,column=2,columnspan=2,padx=5,pady=5)

buttons.append(back_btn)

# ---------------- Theme Toggle ----------------
toggle_btn = tk.Button(
    root,
    text="🌙 Dark Mode",
    font=("Arial",11),
    width=36,
    command=toggle_theme
)

toggle_btn.grid(row=6,column=0,columnspan=4,pady=5)

buttons.append(toggle_btn)

# ---------------- History ----------------
history_label = tk.Label(
    root,
    text="History",
    font=("Arial",12,"bold")
)

history_label.grid(row=7,column=0,columnspan=4,
                   sticky="w",
                   padx=10)

history = tk.Listbox(
    root,
    width=45,
    height=8,
    font=("Arial",10)
)

history.grid(row=8,column=0,columnspan=4,
             padx=10,pady=5)

# ---------------- Clear History ----------------
clear_history_btn = tk.Button(
    root,
    text="Clear History",
    width=36,
    font=("Arial",11),
    command=clear_history
)

clear_history_btn.grid(row=9,column=0,columnspan=4,pady=10)

buttons.append(clear_history_btn)

# ---------------- Start ----------------
toggle_theme()
toggle_theme()

root.mainloop()