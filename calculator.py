import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("300x400")
window.resizable(False, False)


img = tk.PhotoImage(file=calculator_image.png)
icon = tk.PhotoImage(file=Calculator_image.png)
window.iconphoto(True, icon)

fent = tk.Frame(window)
fent.pack()

szamok = tk.Frame(window)
szamok.pack(fill="both", expand="true")

szamsor = ""
elsoszamsor = None
masodikszamsor = None
jel = None
eredmeny = None

fenti_szamok = tk.StringVar()
fenti_szamok.set("")

def on_click_szam(szam):
    global szamsor, fenti_szamok
    szamsor = f"{szamsor}{szam}"
    print(szamsor)
    fenti_szamok.set(f"{fenti_szamok.get()}{szam}")

def on_click_operation(operation):
    global szamsor, elsoszamsor, jel, fenti_szamok
    jel = operation
    elsoszamsor = int(szamsor)
    szamsor = ""
    kozep = f"{elsoszamsor}{operation}"
    print(kozep)
    fenti_szamok.set(f"{fenti_szamok.get()}{operation}")

def on_click_equal():
    global elsoszamsor, szamsor, jel, masodikszamsor, eredmeny, fenti_szamok
    masodikszamsor = int(szamsor)
    if jel == "+":
        eredmeny = elsoszamsor + masodikszamsor
    elif jel == "-":
        eredmeny = elsoszamsor - masodikszamsor
    elif jel == "*":
        eredmeny = elsoszamsor * masodikszamsor
    print(eredmeny)
    elsoszamsor = eredmeny
    masodikszamsor = ""
    fenti_szamok.set(eredmeny)


kiiras = tk.Label(fent, textvariable=fenti_szamok)
kiiras.pack()

tk.Button(szamok, text="1", command=lambda: on_click_szam(1)).grid(row=0, column=0, sticky="nsew")
tk.Button(szamok, text="2", command=lambda: on_click_szam(2)).grid(row=0, column=1, sticky="nsew")
tk.Button(szamok, text="3", command=lambda: on_click_szam(3)).grid(row=0, column=2, sticky="nsew")
tk.Button(szamok, text="+", command=lambda: on_click_operation("+")).grid(row=0, column=3, sticky="nsew")

tk.Button(szamok, text="4", command=lambda: on_click_szam(4)).grid(row=1, column=0, sticky="nsew")
tk.Button(szamok, text="5", command=lambda: on_click_szam(5)).grid(row=1, column=1, sticky="nsew")
tk.Button(szamok, text="6", command=lambda: on_click_szam(6)).grid(row=1, column=2, sticky="nsew")
tk.Button(szamok, text="-", command=lambda: on_click_operation("-")).grid(row=1, column=3, sticky="nsew")

tk.Button(szamok, text="7", command=lambda: on_click_szam(7)).grid(row=2, column=0, sticky="nsew")
tk.Button(szamok, text="8", command=lambda: on_click_szam(8)).grid(row=2, column=1, sticky="nsew")
tk.Button(szamok, text="9", command=lambda: on_click_szam(9)).grid(row=2, column=2, sticky="nsew")
tk.Button(szamok, text="*", command=lambda: on_click_operation("*")).grid(row=2, column=3, sticky="nsew")

tk.Button(szamok, text="0", command=lambda: on_click_szam(0)).grid(row=3, column=0, columnspan=3, sticky="nsew")
tk.Button(szamok, text="=", command=lambda: on_click_equal()).grid(row=3, column=3, sticky="nsew")

for i in range(4):
    szamok.columnconfigure(i, weight=1)

for r in range(4):
    for c in range(4):
        szamok.grid_rowconfigure(r, weight=1)
        szamok.grid_columnconfigure(c, weight=1)

window.mainloop()