import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import re

# Expresiones regulares para validación
VALIDACION_LETRAS = re.compile(r"^[A-Za-z ]+$")
VALIDACION_NUMEROS = re.compile(r"^[0-9-]+$")
VALIDACION_TODO = re.compile(r"^[0-9A-Za-z, ]+$")

class Validaciones:
    def __init__(self, variables, errores):
        self.variables = variables
        self.errores = errores

    def validacion_marca_moto(self) -> bool:
        txt = self.variables['marca'].get()
        if txt == "":
            self.errores['marca'].set("")
            return True
        if VALIDACION_LETRAS.match(txt):
            self.errores['marca'].set("")
            return True
        self.errores['marca'].set("Solo se permiten letras Mayusculas y minusculas")
        return False

    def validacion_modelo_moto(self) -> bool:
        txt = self.variables['modelo'].get()
        if txt == "":
            self.errores['modelo'].set("")
            return True
        if VALIDACION_NUMEROS.match(txt):
            self.errores['modelo'].set("")
            return True
        self.errores['modelo'].set("Solo se permiten numeros Ej: 2020")
        return False

    def validacion_descripcion_moto(self) -> bool:
        txt = self.variables['descripcion'].get()
        if txt == "":
            self.errores['descripcion'].set("")
            return True
        if VALIDACION_LETRAS.match(txt):
            self.errores['descripcion'].set("")
            return True
        self.errores['descripcion'].set("Breve descripcion de la moto")
        return False

    def validacion_ficha_tecnica_moto(self) -> bool:
        txt = self.variables['ficha_tecnica'].get()
        if txt == "":
            self.errores['ficha_tecnica'].set("")
            return True
        if VALIDACION_TODO.match(txt):
            self.errores['ficha_tecnica'].set("")
            return True
        self.errores['ficha_tecnica'].set("Fabricante y cilindraje")
        return False
        
    def validacion_precio_moto(self) -> bool:
        txt = self.variables['precio'].get()
        if txt == "":
            self.errores['precio'].set("")
            return True
        if VALIDACION_TODO.match(txt):
            self.errores['precio'].set("")
            return True
        self.errores['precio'].set("Precio solo se permiten numeros: 0-9")
        return False
        
    def enviar(self):
        # Ejecuta todas las validaciones
        ok = all([
            self.validacion_marca_moto(),
            self.validacion_modelo_moto(),
            self.validacion_descripcion_moto(),
            self.validacion_ficha_tecnica_moto(),
            self.validacion_precio_moto()
        ])

        if not ok:
            messagebox.showerror("Errores de validación", "Por favor corrige los campos marcados en rojo.")
            return False

        messagebox.showinfo("OK", "Formulario válido. ¡Datos guardados!")
        return True

    def limpiar_campos_texto(self):
        for var in self.variables.values():
            var.set("")
        for err in self.errores.values():
            err.set("")