import tkinter as tk
from tkinter.messagebox import askyesno
from controladores.validaciones import Validaciones

class Interfaz():
    def interfaz_grafica():
        # Creacion de la ventana
        root = tk.Tk()
        root.title("Ventana Principal")
        root.geometry("570x485")
        root.resizable(0,0)
        root.config(padx=5, pady=20)

        # Variables de entrada
        variables = {
            'marca': tk.StringVar(root),
            'modelo': tk.StringVar(root),
            'descripcion': tk.StringVar(root),
            'ficha_tecnica': tk.StringVar(root),
            'precio': tk.StringVar(root)
        }

        # Variables de error
        errores = {
            'marca': tk.StringVar(root),
            'modelo': tk.StringVar(root),
            'descripcion': tk.StringVar(root),
            'ficha_tecnica': tk.StringVar(root),
            'precio': tk.StringVar(root)
        }

        # Crear instancia de validaciones
        validador = Validaciones(variables, errores)
        
        # Funcion para verificar si el usuario desea salir del formulario
        def el_usuario_quiere_salir():
            if askyesno("Salir de la aplicacion", "Estas seguro que quieres cerrar la aplicacion"):
                root.destroy()

        # UI
        # Marca de la moto
        tk.Label(root, text="Marca de la Moto").grid(row=0, column=0, pady=(0, 20), sticky="w")
        entry_marca = tk.Entry(root, textvariable=variables['marca'])
        entry_marca.grid(row=0, column=1, padx=(170, 0), pady=(0, 20), sticky="e")
        tk.Label(root, textvariable=errores['marca'], fg="#c1121f").grid(row=1, column=1, sticky="w", pady=(0,6))

        # Modelo de la moto
        tk.Label(root, text="Modelo de la Moto").grid(row=2, column=0, pady=(0, 20), sticky="w")
        entry_modelo = tk.Entry(root, textvariable=variables['modelo'])
        entry_modelo.grid(row=2, column=1, pady=(0, 20), padx=(170, 0))
        tk.Label(root, textvariable=errores['modelo'], fg="#c1121f").grid(row=3, column=1, sticky="w", pady=(0,6))

        # Descripcion de la moto
        tk.Label(root, text="Descripcion de la Moto").grid(row=4, column=0, pady=(0, 20), sticky="w")
        entry_descripcion = tk.Entry(root, textvariable=variables['descripcion'])
        entry_descripcion.grid(row=4, column=1, pady=(0, 20), padx=(170, 0))
        tk.Label(root, textvariable=errores['descripcion'], fg="#c1121f").grid(row=5, column=1, sticky="w", pady=(0,6))

        # Ficha tecnica de la moto
        tk.Label(root, text="Ficha Tecnica: Fabricante y cilindraje").grid(row=6, column=0, sticky="w")
        entry_ficha_tecnica = tk.Entry(root, textvariable=variables['ficha_tecnica'])
        entry_ficha_tecnica.grid(row=6, column=1, pady=(0, 20), padx=(170, 0))
        tk.Label(root, textvariable=errores['ficha_tecnica'], fg="#c1121f").grid(row=7, column=1, sticky="w", pady=(0,6))

        # Precio de la moto
        tk.Label(root, text="Precio de la moto").grid(row=8, column=0, pady=(0, 20), sticky="w")
        entry_precio = tk.Entry(root, textvariable=variables['precio'])
        entry_precio.grid(row=8, column=1, pady=(0, 20), padx=(170, 0))
        tk.Label(root, textvariable=errores['precio'], fg="#c1121f").grid(row=9, column=1, sticky="w", pady=(0,6))

        # Botones
        tk.Button(root, text="Validar Informacion", command=validador.enviar).grid(row=10, column=0, columnspan=2, sticky="we", pady=(0,20))
        tk.Button(root, text="Limpiar", command=validador.limpiar_campos_texto).grid(row=11, column=0, columnspan=2, sticky="we", pady=(0,20))

        # Eventos de validación en vivo
        entry_marca.bind("<KeyRelease>", lambda e: validador.validacion_marca_moto())
        entry_modelo.bind("<KeyRelease>", lambda e: validador.validacion_modelo_moto())
        entry_descripcion.bind("<KeyRelease>", lambda e: validador.validacion_descripcion_moto())
        entry_ficha_tecnica.bind("<KeyRelease>", lambda e: validador.validacion_ficha_tecnica_moto())
        entry_precio.bind("<KeyRelease>", lambda e: validador.validacion_precio_moto())

        # Funcion para confirmar la salida de un usuario del Formulario
        root.protocol("WM_DELETE_WINDOW", el_usuario_quiere_salir)

        # Fin de la ventana
        root.mainloop()