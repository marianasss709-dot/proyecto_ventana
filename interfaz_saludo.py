import tkinter as tk
from tkinter import ttk, messagebox

ventana = tk.Tk() #instanciar ventana principal
ventana.title("saludo interactivo")
ventana.geometry("360x180")

def saludar(): # funcion invocada cuando se hace clic
    nombre = entrada.get().strip() # leer y quitar espacios extremos
    if not nombre: # comprobamos que exista un nombre
        messagebox.showwarning("Dato requerido", "Ingrese su nombre") # Mostrar mensaje de abvertencia
        return # Detener el rpocesamiento si esta vacia
    messagebox.showinfo("saludo", f"¡Hola, {nombre}!") # mostrar mensaje de saludo


ttk.Label(ventana, text="Nombre:").pack(pady=(16,4)) # etiqueta para el campo de entrada
entrada = ttk.Entry(ventana) # campo de una linea
entrada.pack(padx=20, fill="x") # empaquetar con relleno horizontal y margen lateral 
ttk.Button(ventana, text="saludar", command=saludar).pack(padx=30, fill="x") #Boton que invoca la funcion saludar al hacer 
ventana.mainloop() # Ejecutar interfaz
