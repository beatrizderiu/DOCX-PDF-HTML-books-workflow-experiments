
# Convertidor_carpetas.py

Script de Python utilizado desde Visual Studio Code en un entorno virtual con Python 3.11.9.

## Descripción

Este script utiliza la herramienta Marker (versión CPU) para examinar archivos PDF y convertirlos a HTML.

El proceso incluye:

* análisis del PDF
* OCR cuando es necesario
* extracción de imágenes
* generación de HTML con CSS
* generación de archivos auxiliares

## Funcionamiento

El script está pensado para usarse de forma **portable**.

Se copia en una carpeta junto al archivo PDF a convertir.

Al ejecutarse:

1. detecta el primer PDF de la carpeta
2. crea una nueva carpeta con el nombre del PDF
3. dentro coloca:

   * HTML generado
   * imágenes
   * archivos CSS
4. en otra carpeta guarda archivos temporales

Entre los temporales suele aparecer un archivo `.md` que puede abrirse con Calibre.

## Observaciones

* Utiliza Marker en modo CPU (`marker-cpu`) (Marker_single).
* No aprovecha GPU.
* El proceso puede llevar bastante tiempo y exigir mucho al procesador.
* Durante la conversión los ventiladores de la computadora pueden activarse fuertemente.

## Resultados

* En libros de texto el resultado suele ser aceptable.
* En libros muy ilustrados el resultado puede ser imprevisible, aunque en general usable.

## Uso previsto

Exploración de flujos de conversión:

PDF → HTML estructurado

Especialmente útil para experimentar con libros largos o documentos educativos.
