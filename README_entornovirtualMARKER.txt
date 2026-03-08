1. Propósito

Este sistema permite convertir archivos PDF en texto estructurado (Markdown/HTML) utilizando Marker ejecutado sobre Python 3.11 dentro de un entorno virtual aislado.

El entorno evita conflictos con otras versiones de Python instaladas en la máquina.

2. Estructura del sistema

MarkerSystem
│
├── marker_env        → Entorno virtual (NO modificar manualmente)
├── scripts           → Scripts propios de automatización
└── README.txt        → Este documento


3. Requisitos

Python 3.11 instalado
Entorno virtual creado con 3.11
PyTorch (CPU) instalado
marker-pdf instalado

Todo esto ya se encuentra configurado dentro de marker_env.


4. Cómo activar el entorno

Abrir una terminal y ejecutar:
C:\IA_SYSTEMS\MarkerSystem\marker_env\Scripts\activate

Si la activación fue correcta, la terminal mostrará:
(marker_env)


5. Verificar versión de Python

Dentro del entorno activado:
python --version

Debe indicar:
Python 3.11.x


6. Uso general

Una vez activado el entorno, se pueden:
Ejecutar comandos de marker
Ejecutar scripts ubicados en la carpeta scripts
Procesar PDFs ubicados en cualquier disco (ej. D:)

Ejemplo conceptual:
marker "D:\Biblioteca\archivo.pdf"


7. Eliminación del sistema

Si se desea eliminar completamente este sistema:
Borrar la carpeta MarkerSystem
No afecta a otras versiones de Python instaladas


8. Nota importante

Este entorno es independiente de:
Python 3.14
Otros proyectos
Archivos PDF ubicados en otros discos

Solo funciona cuando el entorno está activado.

Si algo no funciona

Verificar intérprete en VS Code: Debe ser: Python 3.11 (marker_env).
Si no lo es, cambiarlo con (ctrl+shift+p) "Python: Select Interpreter".