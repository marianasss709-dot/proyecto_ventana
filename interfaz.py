import tkinter as tk # importa la libreria tkinder y le asigna el alias tk
from tkinter import messagebox, ttk # Importa messagebox y ttk desde tkinder para cuadros de dialogo y widgets

# crear la ventana principal
ventana = tk.Tk() # crea la ventana principal de la aplicacion
ventana.title("Mi primera aplicacion")
ventana.geometry("350x200") # define tamaño y posicion inicial de la ventana

def saludar():
    messagebox.showinfo("saludo", "¡Bienvenido a phyton!") # muestra un mensaje emergente cuando el usuario presiona el boton.


# crea una etiqueta que muestra un texto
etiqueta = ttk.Label(
    ventana,
    text="Aprendiendo Tkinder"
)
etiqueta.pack(pady=20)

# crea un boton interactivo
boton = ttk.Button(
    ventana,
    text="saludar",
    command=saludar # relaciona el boton con la funcion saludar.
)
boton.pack(pady=10)

# mantener la ventana abierta
ventana.mainloop() # inicio el cilo de eventos para que la aplicacion responda a las interacciones del usuario.