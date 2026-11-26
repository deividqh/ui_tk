""" 
LOGICA DEL NEGOCY
Archivo donde quiero que estén los comands de los widgets creados 
Tengo que importar las bibliotecas que necesite.
"""
import tkinter as tk
from tkinter import messagebox, filedialog
import os
import json
import pandas as pd
import csv

def saludar(saludo):
    """ A Eliminar. Solo de Muestra """
    print(f"¡Hola! {saludo} Has hecho clic ✔️")

def limpiar_textos(textos):
    """ A Eliminar. Solo de Muestra """
    for i, t in enumerate(textos):
        t.delete(0, tk.END)
        # t.insert(0, f"Hello Texto {i}")


# El primer parámetro es el título de la ventana y el segundo es el texto
def mostrar_alerta(texto_alerta):
    """ A Eliminar. Solo de Muestra """
    messagebox.showinfo("Titulo", texto_alerta)



def chk_estado(estado_checkbox):
    if estado_checkbox.get():
        print("El checkbox está MARCADO")
    else:
        print("El checkbox está DESMARCADO")


def accion_file_d_to_treeview(ruta_fichero, my_tree_view):
        # print(fd_dataset.get_ruta() + "-" + fd_dataset.entry.get())
        if not ruta_fichero: 
            return 
        print(f"Analizando y leyendo dataset desde: {ruta_fichero}")
        try:
            # =========================================================
            # 1. HUSMEAR EL ARCHIVO (DETECTAR CABECERA)
            # =========================================================
            tiene_cabecera = True # Asumimos True por defecto
            # Abrimos solo un pedacito del archivo para no saturar la memoria
            with open(ruta_fichero, 'r', encoding='utf-8') as f:
                muestra = f.read(2048) # Leemos los primeros 2048 bytes
                try:
                    tiene_cabecera = csv.Sniffer().has_header(muestra)
                except csv.Error:
                    # Si el Sniffer falla (ej. hay muy pocos datos), asumimos que sí tiene
                    pass
            # =========================================================
            # 2. LEER CON PANDAS SEGÚN LO DETECTADO
            # =========================================================
            if tiene_cabecera:
                # Si tiene cabecera, leemos normal
                df = pd.read_csv(ruta_fichero)
                nuevas_cabeceras = df.columns.tolist()
            else:
                # Si NO tiene cabecera, le avisamos a Pandas con header=None 
                # para que no se coma la primera fila de datos.
                df = pd.read_csv(ruta_fichero, header=None)
                # Como no hay cabeceras reales, Pandas las llama 0, 1, 2...
                # Nosotros generamos nombres bonitos: "col0", "col1", "col2"...
                nuevas_cabeceras = [f"col{i}" for i in range(df.shape[1])]
            # =========================================================
            # 3. EXTRAER DATOS E INYECTAR EN LA UI
            # =========================================================
            
            nuevos_datos = df.values.tolist()
            # Inyectamos
            my_tree_view.set_feature_names(nuevas_cabeceras)
            my_tree_view.load_data(nuevos_datos)
            print(f"Carga exitosa: {'Con' if tiene_cabecera else 'Sin'} cabeceras detectadas.")
        except Exception as e:
            print(f"Error al procesar el archivo: {e}")
            messagebox.showerror("Error de lectura", f"No se pudo leer el archivo CSV.\n\nDetalle: {e}")

def _congela_tam(ventana):
    # ■ Congelar el tamaño actual de la ventana raíz para evitar que el Treeview empuje la ventana al cargar datos anchos.
    toplevel = ventana.winfo_toplevel()
    toplevel.update_idletasks()         #  fuerza a Tkinter a actualizar los elementos visuales pendientes de la pantalla sin procesar otros eventos del usuario  
    toplevel.geometry(toplevel.winfo_geometry())


# 3. Lógica para dibujar dinámicamente "en caliente"
def cambiar_grafico(combo_tipo, grafico_principal):
    import numpy as np
    tipo = combo_tipo.get_valor()
    
    # PASO 1: Limpiamos el lienzo anterior
    grafico_principal.limpiar()
    
    # PASO 2: Escribimos código puro de Matplotlib sobre grafico_principal.ax
    if tipo == "Scatter (Dispersión)":
        x = np.random.rand(50)
        y = np.random.rand(50)
        colores = np.random.rand(50)
        areas = (30 * np.random.rand(50))**2  
        
        # Usamos ax.scatter nativo
        grafico_principal.ax.scatter(x, y, s=areas, c=colores, alpha=0.5, cmap='viridis')
        grafico_principal.ax.set_title("Gráfico de Burbujas")
        grafico_principal.ax.grid(True, linestyle=":", alpha=0.6)

    elif tipo == "Pie (Tarta)":
        etiquetas = ['Python', 'C++', 'Ruby', 'Java']
        tamanos = [215, 130, 245, 210]
        colores = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue']
        explode = (0.1, 0, 0, 0)  # Resaltar Python
        
        # Usamos ax.pie nativo
        grafico_principal.ax.pie(tamanos, explode=explode, labels=etiquetas, colors=colores,
                                    autopct='%1.1f%%', shadow=True, startangle=140)
        grafico_principal.ax.set_title("Uso de Lenguajes")

    elif tipo == "Heatmap (Mapa de Calor)":
        # Si quieres usar Seaborn, ¡también puedes! Seaborn dibuja sobre el 'ax' que le pases
        import seaborn as sns
        datos_matriz = np.random.rand(10, 12)
        
        # Le pasamos nuestro ax a Seaborn
        sns.heatmap(datos_matriz, ax=grafico_principal.ax, cmap="YlGnBu", cbar=True)
        grafico_principal.ax.set_title("Mapa de Calor con Seaborn")

    # PASO 3: Redibujamos para aplicar los cambios a Tkinter
    grafico_principal.actualizar()

    