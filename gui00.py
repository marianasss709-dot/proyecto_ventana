import tkinter as tk # importar las herramientas graficas y le asigna el alias tk

ventana = tk.Tk() # Crear una sola ventana de raiz
ventana.title("Mi primer ventana") # texto de la barra de titulo
ventana.geometry("400x220") # Ancho de 400 y alto de 220 pixeles
ventana.resizable(True, True) # pemitir cambiar el ancho, no el alto

ventana.mainloop()