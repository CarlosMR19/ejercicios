import tkinter as tk

class Motos():
    def __init__(self, root):
        self.root = root
        self.marca_moto = tk.StringVar(root)
        self.modelo_moto = tk.StringVar(root)
        self.descripcion_moto = tk.StringVar(root)
        self.ficha_tecnica = tk.StringVar(root)
        self.precio = tk.StringVar(root)