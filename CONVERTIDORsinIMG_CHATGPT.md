CONVERTIDORsinIMG_CHATGPT.

# CONVERTIDORsinIMG_CHATGPT.py

## Qué hace

Script experimental para convertir PDF a texto/HTML usando Marker, intentando evitar el procesamiento de imágenes.

## Herramienta principal

Marker (CPU).

## Origen

Script desarrollado con ayuda de la versión gratuita de ChatGPT mientras se intentaba hacer funcionar Marker dentro de un entorno virtual de Python.

## Objetivo del experimento

Intentar que Marker procesara solo el texto del PDF, sin intentar rescatar o procesar las imágenes del libro.

La idea era simplificar el proceso y hacerlo más rápido para libros donde solo interesa el texto.

## Resultado

El script llegó a ejecutarse sin errores, lo cual fue importante porque Marker había sido difícil de configurar dentro del entorno virtual.

Sin embargo, el proceso seguía siendo bastante pesado para la computadora.

## Observaciones

El flujo completo con Marker resultó excesivo si el objetivo era obtener solo texto del PDF.

Después de este experimento se optó por trabajar a partir de archivos de Word u otros métodos más simples para extraer texto desde PDF.

## Estado del script

Funciona, pero no se continuó desarrollando porque el proceso completo resultaba demasiado pesado para la tarea buscada.
