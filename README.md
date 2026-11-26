# ui_tk

`ui_tk` reúne componentes reutilizables de Python para construir interfaces de escritorio con Tkinter. La aplicación de ejemplo, **Sistema de Pestañas Secuenciales**, muestra cómo organizar controles en pestañas, colocar widgets mediante una matriz y visualizar datos en tablas. Se ejecuta localmente y puede abrir archivos CSV desde un selector de archivos.

## Clonar y ejecutar en Windows

Necesitas Git y Python 3.13 con Tkinter. La copia local se comprobó con Python 3.13.1 y Tk 8.6. Ejecuta estos comandos en PowerShell desde la carpeta donde quieras crear el directorio `ui_tk`.

```powershell
git clone https://github.com/deividqh/ui_tk.git
cd ui_tk
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Los comandos llaman directamente al Python del entorno virtual. `requirements.txt` fija las versiones de NumPy y pandas. Para comprobar que Tkinter funciona, ejecuta `.\.venv\Scripts\python.exe -m tkinter`. Debería abrirse una ventana de prueba.

### Ejecutar la copia local con gráficos

La copia local revisada incorpora una pestaña de gráficos que todavía no figura en la revisión publicada `fddc7f3`. Si tu `main.py` incluye **Graficas con Matplotlib**, instala también estas dependencias después de `requirements.txt`.

```powershell
.\.venv\Scripts\python.exe -m pip install matplotlib seaborn
.\.venv\Scripts\python.exe main.py
```

Esa copia importa Matplotlib al arrancar. La opción de mapa de calor importa Seaborn al seleccionarla. La pestaña incluye ejemplos de dispersión, tarta y mapa de calor con datos de demostración.

## Qué puedes probar

| Pestaña | Qué muestra |
| --- | --- |
| **Entry & my_listbox** | Campos de nombre y apellidos, una lista y botones de ejemplo. Puedes probar la alerta y el borrado de los campos. |
| **my_Slide** | Controles deslizantes con distintos rangos y posiciones de etiqueta. |
| **my_FileDialog** | Selectores de archivos con filtros y posiciones de botón configurables. |
| **Varios Widgets** y **my_Radio** | Listas desplegables, una casilla y botones de opción verticales u horizontales en la revisión publicada. |
| **my_tree** | Tabla con datos de ejemplo, cabeceras definidas en código y un formulario que muestra los valores de la fila seleccionada. |
| **my_tree - Custom** | Tabla que carga un CSV mediante un selector independiente y una función de `logica_ui_tk.py`. |
| **my_treecsv** | Tabla con selector de CSV integrado, campo de delimitador y formulario configurable. |

Los botones de alta, borrado y actualización de las tablas son ejemplos de conexión de funciones a botones. En la demo imprimen un mensaje en la terminal. Los cambios en los campos del formulario no se guardan en el CSV.

## Abrir un CSV con My_TreeCSV

1. Abre la pestaña **my_treecsv**.
2. Deja **Delimiter** vacío para que el visor intente detectar el separador o escribe el separador del archivo, como `,` o `;`.
3. Pulsa **Buscar CSV** y selecciona el archivo. La carga se ejecuta al confirmar la selección.
4. Selecciona una fila en la tabla para ver sus valores en los campos configurados. Las barras de desplazamiento permiten recorrer las filas y columnas de la tabla.

El lector intenta reconocer la codificación y detectar si la primera fila contiene cabeceras. Si detecta que el archivo no tiene cabeceras, genera nombres como `col0`, `col1` y `col2`. Cuando el campo del delimitador está vacío, usa el separador detectado o una coma si falla la detección. El separador queda en el campo después de la carga, así que puedes borrarlo antes de abrir otro archivo para volver a detectarlo.

Para probar la carga, crea un archivo `contactos.csv` en UTF-8 con estas seis columnas. La pestaña de ejemplo configura campos para algunas de ellas por índice.

```csv
ID,Nombre,Apellido1,Apellido2,Telefono,Ciudad
1,Ana,Garcia,Lopez,5551234,Madrid
2,Juan,Perez,Gomez,5555678,Vigo
3,Lucia,Martin,Ruiz,5559012,Murcia
```

## Reutilizar los componentes

`Pestanas_by_Step` recibe un diccionario de identificadores y títulos. `get_p()` devuelve el contenedor de una pestaña. Puedes permitir el acceso libre con `mode_step=False` o usar el modo secuencial para avanzar por pasos.

`Nivel_2` organiza los widgets de cada contenedor. Crea los widgets de Tkinter con `panel.frame` como padre o usa los métodos `panel.my_*()`. Cada lista de `draw()` representa una fila. `+` amplía la celda anterior y `_` deja una celda vacía.

```python
import tkinter as tk

from ui_tk.row_draw import Nivel_2

ventana = tk.Tk()
ventana.title("Visor CSV")

panel = Nivel_2(ventana, shape="1x2")
visor = panel.my_tree_csv(
    titulo="Datos del archivo",
    textos=[[0, "+"], [">>>"]],
    textos_height=150,
)
panel.draw([[visor, "+"]])

ventana.mainloop()
```

En `My_TreeCSV`, `textos=None` desactiva el formulario y `textos=[]` lo genera con un campo por columna. También puedes pasar una matriz con nombres de cabecera o índices desde cero. `>>>` agrega en vertical las columnas posteriores al mayor índice indicado. `textos_height` configura la altura solicitada, en píxeles, del área de formulario con desplazamiento vertical. `acciones` acepta pares de texto y función para conectar tus propios botones.

## Estructura del proyecto

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Crea la ventana y configura las pestañas de la demostración. |
| `logica_ui_tk.py` | Contiene las funciones que conectan los controles con acciones de ejemplo y la carga externa de CSV. |
| `ui_tk/row_draw.py` | Implementa `Nivel_2` y los widgets reutilizables, entre ellos `My_Tree` y `My_TreeCSV`. |
| `ui_tk/pestanas_dicc.py` | Implementa las pestañas y su navegación. |
| `ui_tk/Familia.py` | Contiene una implementación independiente para agrupar widgets y operarlos en conjunto. |
| `ui_tk/formularioNinja.py` | Contiene `Formulario_Ninja`, un componente auxiliar para una ventana desplazable y expandible. |
| `requirements.txt` | Declara las versiones de NumPy y pandas. |

## Problemas frecuentes

- **`ModuleNotFoundError` para NumPy o pandas.** Instala `requirements.txt` con el mismo Python del entorno virtual que usas para ejecutar `main.py`.
- **Falla la prueba de Tkinter.** Comprueba que la instalación de Python incluya Tcl/Tk y que estés ejecutando el comando en una sesión de escritorio.
- **El CSV aparece en una sola columna.** Revisa el campo **Delimiter** e indica el separador real del archivo antes de seleccionarlo de nuevo.
- **Los encabezados aparecen como datos o falta la primera fila.** La detección de cabecera usa una muestra y puede fallar con archivos muy cortos o ambiguos. Prueba con una primera fila de nombres de columna claramente diferenciada.
