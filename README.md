# ui_tk

**Crea interfaces de escritorio con Tkinter a partir de un diccionario de pestañas y una matriz de widgets.**

Con `ui_tk`, defines los títulos de las pestañas en un diccionario y dibujas el contenido de cada una con listas de Python. Cada lista representa una fila, y cada elemento indica qué widget va en esa posición, dónde queda un hueco o cuánto espacio ocupa un control. También puedes usar la misma matriz directamente en una ventana sin pestañas.

`main.py` es una demostración de estas herramientas. Sus pestañas, controles y datos son ejemplos que puedes sustituir por los de tu aplicación.

## Clonar y ejecutar en Windows

Necesitas Git y Python 3.13 con Tkinter. La copia local se comprobó con Python 3.13.1 y Tk 8.6. Ejecuta los siguientes comandos en PowerShell desde la carpeta donde quieras clonar el repositorio.

```powershell
git clone https://github.com/deividqh/ui_tk.git
cd ui_tk
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install matplotlib
.\.venv\Scripts\python.exe main.py
```

Se abrirá la ventana de demostración **Sistema de Pestañas Secuenciales**. Los comandos usan el Python del entorno virtual directamente. `requirements.txt` instala NumPy y pandas, y el comando siguiente instala Matplotlib, que `row_draw.py` importa al arrancar.

Para probar el **Mapa de Calor** de la demo, instala también Seaborn con `.\.venv\Scripts\python.exe -m pip install seaborn`. Para comprobar Tkinter, ejecuta `.\.venv\Scripts\python.exe -m tkinter`.

## Crea tu propia interfaz

### 1. Define las pestañas con un diccionario

Cada clave identifica una pestaña desde el código y su valor es el título que verá el usuario. Las pestañas aparecen en el orden del diccionario. `TABS.get_p("dat")` devuelve el frame asociado a la clave `dat`.

### 2. Coloca los widgets con una matriz

Crea un `Nivel_2` para la pestaña y usa `F1.frame` como padre de tus widgets. `shape="7x6"` inicializa una cuadrícula de siete filas y seis columnas. Al llamar a `F1.draw(matrix)`, las posiciones de la matriz se convierten en filas y columnas de Tkinter.

| Elemento | Efecto en `draw()` |
| --- | --- |
| Un widget, como `txt_nom` | Coloca el widget en esa celda. |
| `"+"` o `"x"` | Extiende una columna el widget situado a la izquierda. Repite el símbolo para abarcar más columnas. |
| `"_"`, `"-"` o `None` | Reserva una celda vacía. |
| Una fila como `[20]` | Configura un alto mínimo de 20 píxeles para esa fila. |

### 3. Agrupa widgets y asigna acciones

`F1.family.formar("textos", [...])` registra un grupo de widgets con nombre. Puedes recuperar el grupo con `familiares("textos")` o usar métodos como `clean_family()` para limpiar los campos y `active_family()` para activar o desactivar los controles compatibles.

Este ejemplo reúne los tres pasos. Crea dos pestañas y dibuja un formulario en **Datos**. La segunda queda disponible para añadir más controles.

```python
import tkinter as tk

from ui_tk.pestanas_dicc import Pestanas_by_Step
from ui_tk.row_draw import Nivel_2

ventana = tk.Tk()
ventana.title("Mi aplicación")

# ■ PESTAÑAS
configuracion_pestanas = {
    "dat": "Datos",
    "res": "Resumen",
}
TABS = Pestanas_by_Step(ventana, configuracion_pestanas, mode_step=False)
TABS.pack(fill="both", expand=True, padx=10, pady=10)

# ■ FRAME Y WIDGETS
F1 = Nivel_2(TABS.get_p("dat"), shape="7x6", padx=15, pady=7)
lbl_nom = tk.Label(F1.frame, text="Nombre", anchor="w")
txt_nom = tk.Entry(F1.frame)
lbl_ape1 = tk.Label(F1.frame, text="Primer apellido", anchor="w")
txt_ape1 = tk.Entry(F1.frame)
lbl_ape2 = tk.Label(F1.frame, text="Segundo apellido", anchor="w")
txt_ape2 = tk.Entry(F1.frame)
listbox = tk.Listbox(F1.frame)
btn_add = tk.Button(F1.frame, text="Añadir")
btn_upt = tk.Button(F1.frame, text="Actualizar")
btn_del = tk.Button(F1.frame, text="Borrar campos")

# ■ MATRIZ Y DIBUJO
matrix = [
    [20],
    [lbl_nom, txt_nom, "+", "+", "+", "_"],
    [10],
    [lbl_ape1, txt_ape1, "_", lbl_ape2, txt_ape2],
    ["-", listbox, "+", "+", "+", "-"],
    [40],
    [btn_add, btn_upt, "+", "_", btn_del],
]
F1.draw(matrix)

# ■ FAMILIAS Y COMANDOS
F1.family.formar("textos", [txt_nom, txt_ape1, txt_ape2])
F1.family.formar("crud", [btn_add, btn_upt, btn_del])
btn_del.configure(command=lambda: F1.family.clean_family("textos"))

ventana.mainloop()
```

**Sin pestañas.** Omite `Pestanas_by_Step` y crea el panel con `Nivel_2(ventana, shape="7x6", padx=15, pady=7)`. Los widgets, la matriz y las familias funcionan igual.

**Navegación por pasos.** Usa `mode_step=True` para empezar con la primera pestaña disponible y avanzar de forma secuencial. En ese modo, `b_botones_cursor=True` muestra los controles de avance y bloqueo.

### Separa la lógica de la interfaz

Puedes llevar los comandos a un módulo propio. `logica_ui_tk.py` contiene ejemplos de esas funciones. Para probarlos, añade el siguiente bloque antes de `ventana.mainloop()`. `Borrar campos` pasa los campos de la familia `textos` a la función de limpieza y `Añadir` abre una alerta de demostración.

```python
import logica_ui_tk as cmd

btn_del.configure(
    command=lambda: cmd.limpiar_textos(F1.family.familiares("textos"))
)
btn_add.configure(
    command=lambda: cmd.mostrar_alerta("Texto de Alerta de Prueba")
)
```

## Componentes de ejemplo

`Nivel_2` admite controles normales de Tkinter y ofrece métodos para crear controles compuestos. En `main.py` puedes ver ejemplos de selectores de archivo, listas, deslizadores, botones de opción, gráficos y tablas.

**My_TreeCSV** reúne una tabla y un selector de CSV. Para probarlo, abre la pestaña **my_treecsv**, pulsa **Buscar CSV** y selecciona un archivo. Puedes escribir el separador en **Delimiter** o dejar el campo vacío para que el lector intente detectarlo. Borra el valor del campo antes de abrir otro CSV si quieres volver a detectar su separador.

Al crear el control con `F1.my_tree_csv()`, puedes usar `textos=None` para ocultar los campos de detalle, `textos=[]` para generar un campo por columna o una matriz para elegir y ordenar los campos. `textos_height` define la altura solicitada del área de detalle con desplazamiento vertical. Las acciones de las tablas en `main.py` son demostraciones de callbacks. La aplicación de ejemplo lee los CSV y deja intactos los archivos de origen.

## Estructura del proyecto

### Núcleo obligatorio

Conserva estos archivos al reutilizar el paquete completo. Cada interfaz puede elegir qué clases usa.

| Archivo | Responsabilidad |
| --- | --- |
| `ui_tk/row_draw.py` | Define `Nivel_2`, el dibujo por matriz, los widgets compuestos y la implementación de familias que usa `Nivel_2.family`. |
| `ui_tk/pestanas_dicc.py` | Define `Pestanas_by_Step`, con navegación libre o secuencial. |
| `ui_tk/Familia.py` | Proporciona la clase de agrupación de widgets para uso independiente. |
| `ui_tk/formularioNinja.py` | Define `Formulario_Ninja`, un formulario con funciones de desplazamiento y expansión. |
| `ui_tk/__init__.py` | Identifica el directorio `ui_tk` como paquete de Python. |

### Ejemplos y lógica opcional

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Punto de entrada de la demostración. Para tu aplicación puedes crear tu propio punto de entrada. |
| `logica_ui_tk.py` | Funciones de ejemplo conectadas a los controles de la demo. `main.py` lo importa para ejecutar la demostración. Tu aplicación puede definir sus propios comandos. |

`requirements.txt` se usa durante la instalación para fijar las versiones de NumPy y pandas. Matplotlib se instala en un paso aparte.
