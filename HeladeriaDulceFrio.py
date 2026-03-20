import tkinter as tk

# -----------------------------
# COLORES
# -----------------------------
BG = "#ffa7a7"
CARD = "#ffd7d7"
PRIMARY = "#c083a2"
SECONDARY = "#cc74b2"
TEXT = "#333"

# -----------------------------
# DATOS
# -----------------------------
sabores = [
    "Chocolate","Vainilla","Frutilla","Dulce de leche",
    "Granizado","Limón","Banana split","Menta granizada"
]

palitos_agua = {"Frutilla":500,"Naranja":500,"Limón":500}
extras = {"Palito bombón":800,"Bombón suizo":900}
tortas = {"Torta Oreo":4500,"Torta Milka":5000,"Torta Frutilla":4200}

# NUEVO: BOCHAS
bochas = {
    "Chocolate": 500,
    "Vainilla": 500,
    "Frutilla": 500,
    "Dulce de leche": 500
}

# -----------------------------
# VARIABLES
# -----------------------------
pedido_total = []
clientes = 0
gustos_elegidos = []

# -----------------------------
# FUNCIONES HELADO
# -----------------------------
def max_sabores():
    t = tamano.get()
    if t == "1/4": return 2
    elif t == "1/2": return 3
    elif t == "1": return 4
    return 0

def agregar_sabor():
    seleccion = lista_sabores.curselection()

    if not tamano.get():
        resultado.config(text="Elegí tamaño primero")
        return

    if not seleccion:
        return

    if len(gustos_elegidos) >= max_sabores():
        resultado.config(text=f"Máximo {max_sabores()} sabores")
        return

    sabor = sabores[seleccion[0]]
    gustos_elegidos.append(sabor)
    actualizar_sabores()

def actualizar_sabores():
    texto = "Sabores elegidos:\n"
    for s in gustos_elegidos:
        texto += f"• {s}\n"
    label_sabores.config(text=texto)

def precio_helado():
    return {"1/4":2000,"1/2":3500,"1":6000}.get(tamano.get(),0)

def agregar_helado():
    if not gustos_elegidos:
        resultado.config(text="Elegí sabores")
        return

    precio = precio_helado()
    sabores_txt = ", ".join(gustos_elegidos)

    pedido_total.append(f"Helado {tamano.get()}kg ({sabores_txt}) - ${precio}")

    gustos_elegidos.clear()
    actualizar_sabores()
    resultado.config(text="Helado agregado")

# -----------------------------
# FUNCIONES GENERALES
# -----------------------------
def agregar_item(lista, diccionario, nombre, cantidad_var):
    seleccion = lista.curselection()

    if seleccion:
        key = list(diccionario.keys())[seleccion[0]]
        cantidad = cantidad_var.get()
        total = diccionario[key] * cantidad

        pedido_total.append(f"{nombre} {key} x{cantidad} - ${total}")
        resultado.config(text=f"{nombre} agregado x{cantidad}")

def generar_ticket():
    global clientes
    clientes += 1

    total = 0
    ticket = "------ HELADERÍA ------\n"
    ticket += f"Cliente N°: {clientes}\n\n"

    for item in pedido_total:
        ticket += item + "\n"
        total += int(item.split("$")[-1])

    ticket += f"\nTOTAL: ${total}"
    resultado.config(text=ticket)

# -----------------------------
# VENTANA
# -----------------------------
ventana = tk.Tk()
ventana.title("Heladería Dulce Frio 🍦")
ventana.geometry("900x650")
ventana.config(bg=BG)

contenedor = tk.Frame(ventana, bg=BG)
contenedor.pack(fill="both", expand=True, padx=10, pady=10)

# IZQUIERDA
izquierda = tk.Frame(contenedor, bg=BG)
izquierda.pack(side="left", fill="both", expand=True)

# DERECHA
derecha = tk.Frame(contenedor, bg=BG, width=250)
derecha.pack(side="right", fill="y")

# -----------------------------
# CUADRO 1 (HELADOS)
# -----------------------------
cuadro1 = tk.Frame(izquierda, bg=CARD, bd=1, relief="solid")
cuadro1.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")

tk.Label(cuadro1, text="Sabores", bg=CARD, font=("Arial", 12, "bold")).pack()

lista_sabores = tk.Listbox(cuadro1, height=5)
for s in sabores:
    lista_sabores.insert(tk.END, s)
lista_sabores.pack(pady=5)

btns = tk.Frame(cuadro1, bg=CARD)
btns.pack()

tk.Button(btns, text="Agregar sabor", bg=PRIMARY, fg="white",
          command=agregar_sabor).grid(row=0, column=0, padx=3)

tk.Button(btns, text="Agregar helado", bg=SECONDARY, fg="white",
          command=agregar_helado).grid(row=0, column=1, padx=3)

tamano = tk.StringVar()

tk.Label(cuadro1, text="Tamaño", bg=CARD, font=("Arial", 11, "bold")).pack(pady=(10,0))

for t in [("1/4","1/4"),("1/2","1/2"),("1 kg","1")]:
    tk.Radiobutton(cuadro1, text=t[0], variable=tamano, value=t[1], bg=CARD).pack()

label_sabores = tk.Label(cuadro1, text="Sabores elegidos:\n", bg=CARD, justify="left")
label_sabores.pack(pady=5)

# -----------------------------
# NUEVO: BOCHAS
# -----------------------------
tk.Label(cuadro1, text="Bochas", bg=CARD, font=("Arial", 11, "bold")).pack(pady=(10,0))

lista_bochas = tk.Listbox(cuadro1, height=4)
for b in bochas:
    lista_bochas.insert(tk.END, b)
lista_bochas.pack(pady=5)

cantidad_bochas = tk.IntVar(value=1)

for txt, val in [("1",1),("2",2),("3",3)]:
    tk.Radiobutton(cuadro1, text=txt, variable=cantidad_bochas, value=val, bg=CARD).pack()

tk.Button(cuadro1, text="Agregar Bocha", bg=PRIMARY, fg="white",
          command=lambda: agregar_item(lista_bochas, bochas, "Bocha", cantidad_bochas)).pack(pady=5)

# -----------------------------
# CUADRO 2 (PALITOS)
# -----------------------------
cuadro2 = tk.Frame(izquierda, bg=CARD, bd=1, relief="solid")
cuadro2.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

tk.Label(cuadro2, text="Palitos de agua", bg=CARD, font=("Arial", 12, "bold")).pack()

lista_palitos = tk.Listbox(cuadro2, height=5)
for p in palitos_agua:
    lista_palitos.insert(tk.END, p)
lista_palitos.pack(pady=5)

cantidad_palitos = tk.IntVar(value=1)

for txt, val in [("1",1),("Media docena (6)",6),("Docena (12)",12)]:
    tk.Radiobutton(cuadro2, text=txt, variable=cantidad_palitos, value=val, bg=CARD).pack()

tk.Button(cuadro2, text="Agregar Palito", bg=PRIMARY, fg="white",
          command=lambda: agregar_item(lista_palitos, palitos_agua, "Palito", cantidad_palitos)).pack(pady=5)

# -----------------------------
# CUADRO 3 (EXTRAS + TORTAS)
# -----------------------------
cuadro3 = tk.Frame(izquierda, bg=CARD, bd=1, relief="solid")
cuadro3.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")

# EXTRAS
sub1 = tk.Frame(cuadro3, bg=CARD)
sub1.pack(side="left", expand=True, fill="both", padx=10)

tk.Label(sub1, text="Extras", bg=CARD, font=("Arial", 12, "bold")).pack()

lista_extras = tk.Listbox(sub1, height=5)
for e in extras:
    lista_extras.insert(tk.END, e)
lista_extras.pack(pady=5)

cantidad_extras = tk.IntVar(value=1)
for txt, val in [("1",1),("6",6),("12",12)]:
    tk.Radiobutton(sub1, text=txt, variable=cantidad_extras, value=val, bg=CARD).pack()

tk.Button(sub1, text="Agregar Extra", bg=PRIMARY, fg="white",
          command=lambda: agregar_item(lista_extras, extras, "Extra", cantidad_extras)).pack()

# TORTAS
sub2 = tk.Frame(cuadro3, bg=CARD)
sub2.pack(side="right", expand=True, fill="both", padx=10)

tk.Label(sub2, text="Tortas", bg=CARD, font=("Arial", 12, "bold")).pack()

lista_tortas = tk.Listbox(sub2, height=5)
for t in tortas:
    lista_tortas.insert(tk.END, t)
lista_tortas.pack(pady=5)

cantidad_tortas = tk.IntVar(value=1)
for txt, val in [("1",1),("2",2),("3",3)]:
    tk.Radiobutton(sub2, text=txt, variable=cantidad_tortas, value=val, bg=CARD).pack()

tk.Button(sub2, text="Agregar Torta", bg=PRIMARY, fg="white",
          command=lambda: agregar_item(lista_tortas, tortas, "Torta", cantidad_tortas)).pack()

# GRID
izquierda.grid_rowconfigure(0, weight=1)
izquierda.grid_rowconfigure(1, weight=2)
izquierda.grid_columnconfigure(0, weight=1)
izquierda.grid_columnconfigure(1, weight=1)

# -----------------------------
# TICKET
# -----------------------------
tk.Label(derecha, text="Ticket", bg=BG, font=("Arial", 14, "bold")).pack()

resultado = tk.Label(derecha, text="", bg=CARD, justify="left",
                     anchor="nw", width=30, height=25, bd=1, relief="solid")
resultado.pack(pady=10)

tk.Button(derecha, text="Generar Ticket", bg=SECONDARY, fg="white",
          command=generar_ticket).pack()

# -----------------------------
# INICIO
# -----------------------------
ventana.mainloop()