import tkinter as tk
from tkinter import ttk, filedialog

raiz = tk.Tk() # ventana principal

def abrir_ayuda():
    ayuda = tk.Toplevel(raiz) # crea ventana secundaria
    ayuda.title("Ayuda") # establece el titulo de la ventana de ayuda
    ttk.Label(ayuda, text="use el botón para seleccionar un archivo").pack(padx=15, pady=15) #empaqueta la etiqueta de ayuda con margen

def seleccionar():
    ruta = filedialog.askopenfilename(title="seleccionar archivo") # abrir cuadro de dialogo para seleccionar un archivo
    if ruta: # una cancelacion si no selecciona el archivo
        etiqueta.configure(text=ruta) # cambiar el texto de la etiqueta para mostrar la ruta del archivo seleccionado

ttk.Button(raiz, text="Ayuda", command=abrir_ayuda).pack(pady=8) # Boton para abrir ventana de ayuda
ttk.Button(raiz, text="Abrir archivo", command=seleccionar).pack(pady=8) # Boton para abrir cuadro de dialogo de seleccion de archivo
etiqueta = ttk.Label(raiz, text="Sin archivo") # etiqueta para mostrar la ruta del archivo seleccionado
raiz.mainloop()