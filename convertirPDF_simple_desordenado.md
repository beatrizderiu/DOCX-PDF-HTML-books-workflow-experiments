# convertirPDF_simple_desordenado.py

## Qué hace

Convierte archivos PDF a HTML usando Marker.

## Herramienta principal

Marker (versión CPU).

## Descripción

Este script es una versión previa del script **Convertidor_carpetas.py**.

El proceso analiza el PDF, extrae texto e imágenes y genera un archivo HTML con recursos asociados.

## Cómo se usa

Se coloca el script en una carpeta con un archivo PDF y se ejecuta desde Python (por ejemplo desde Visual Studio Code en un entorno virtual).

## Resultado

El script funciona y genera correctamente el HTML y los archivos asociados.

## Problema

No organiza los resultados en una carpeta nueva.

Todos los archivos generados quedan mezclados en la carpeta raíz.

Además genera una carpeta de caché donde aparece un archivo `.md` con el contenido intermedio generado por Marker.

## Observaciones

Debido a que no organiza los archivos, la carpeta puede quedar desordenada si se ejecuta varias veces.

Por ese motivo luego se creó el script **Convertidor_carpetas.py**, que agrega la organización automática de resultados.
