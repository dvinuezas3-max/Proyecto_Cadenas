import tkinter as tk

# =========================
# Datos iniciales
# =========================
palabras = ["programacion", "python", "git", "vector", "cadena", "lista"]

# =========================
# Funciones auxiliares
# =========================
def limpiar_salida():
    salida.delete(1.0, tk.END)

def mostrar_explicacion(texto):
    explicacion.config(text=texto)

# =========================
# Funciones del algoritmo
# =========================
def mostrar_palabras():
    mostrar_explicacion(
        "Esta acción recorre el vector y muestra cada palabra almacenada. "
        "Permite visualizar los datos originales."
    )
    limpiar_salida()
    for palabra in palabras:
        salida.insert(tk.END, f"- {palabra}\n")


def convertir_mayusculas():
    mostrar_explicacion(
        "Convierte cada palabra del vector a letras mayúsculas. "
        "Demuestra el uso de funciones de manipulación de cadenas."
    )
    limpiar_salida()
    salida.insert(tk.END, [p.upper() for p in palabras])


def concatenar_palabras():
    mostrar_explicacion(
        "Une todos los elementos del vector en una sola cadena de texto, "
        "separándolos por espacios."
    )
    limpiar_salida()
    salida.insert(tk.END, " ".join(palabras))


def filtrar_palabras_largas():
    mostrar_explicacion(
        "Selecciona únicamente las palabras que tienen más de 6 caracteres, "
        "aplicando una condición sobre el vector."
    )
    limpiar_salida()
    salida.insert(tk.END, [p for p in palabras if len(p) > 6])


def ordenar_palabras():
    mostrar_explicacion(
        "Ordena alfabéticamente las palabras del vector utilizando un algoritmo "
        "de ordenamiento incorporado."
    )
    limpiar_salida()
    salida.insert(tk.END, sorted(palabras))


def filtrar_con_a():
    mostrar_explicacion(
        "Filtra y muestra las palabras que contienen la letra 'a', "
        "sin importar si está en mayúscula o minúscula."
    )
    limpiar_salida()
    salida.insert(tk.END, [p for p in palabras if "a" in p.lower()])


def invertir_cadena():
    mostrar_explicacion(
        "Concatena las palabras y luego invierte completamente la cadena resultante, "
        "mostrando el texto de forma inversa."
    )
    limpiar_salida()
    cadena = " ".join(palabras)
    salida.insert(tk.END, cadena[::-1])


# =========================
# Ventana principal
# =========================
ventana = tk.Tk()
ventana.title("Simulador de Algoritmos - Cadenas y Vectores")
ventana.geometry("650x560")

# =========================
# Título
# =========================
tk.Label(
    ventana,
    text="SIMULADOR DE MANIPULACIÓN DE CADENAS Y VECTORES",
    font=("Arial", 11, "bold")
).pack(pady=8)

# =========================
# Área de explicación
# =========================
explicacion = tk.Label(
    ventana,
    text="Seleccione una opción para ver la explicación del algoritmo.",
    fg="darkgreen",
    wraplength=600,
    justify="center"
)
explicacion.pack(pady=6)

# =========================
# Botones
# =========================
tk.Button(ventana, text="1. Mostrar lista original", width=50, command=mostrar_palabras).pack(pady=2)
tk.Button(ventana, text="2. Convertir a mayúsculas", width=50, command=convertir_mayusculas).pack(pady=2)
tk.Button(ventana, text="3. Concatenar palabras", width=50, command=concatenar_palabras).pack(pady=2)
tk.Button(ventana, text="4. Filtrar palabras > 6 caracteres", width=50, command=filtrar_palabras_largas).pack(pady=2)
tk.Button(ventana, text="5. Ordenar palabras alfabéticamente", width=50, command=ordenar_palabras).pack(pady=2)
tk.Button(ventana, text="6. Filtrar palabras con 'a'", width=50, command=filtrar_con_a).pack(pady=2)
tk.Button(ventana, text="7. Invertir cadena concatenada", width=50, command=invertir_cadena).pack(pady=2)

# =========================
# Área de salida
# =========================
salida = tk.Text(ventana, height=8, width=75)
salida.pack(pady=10)

# =========================
# Ejecutar aplicación
# =========================
ventana.mainloop()
