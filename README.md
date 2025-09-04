# Face Detection Demo

Es un proyecto muy simple en **Python + OpenCV** para probar detección de caras en tiempo real.

## ¿Qué hace?

- Abre la cámara del ordenador.
- Detecta caras utilizando el clasificador Haar Cascade (incluido en OpenCV).
- Dibuja un rectángulo alrededor de la cara detectada.
- Pulsa **Espacio** para cambiar el color del rectángulo (verde o rojo).
- Pulsa **Q** para cerrar el programa.

## Buenas prácticas y convenciones usadas

Este proyecto sigue las convenciones de PEP8, la guía de estilo de Python:

- Indentación de 4 espacios, en lugar de llaves {} como en C# o JavaScript, tampoco se usan ;
- Variables y funciones → snake_case (ej: face_cascade, main()).
- Clases → CamelCase (ej: FaceDetector).
- Constantes → MAYÚSCULAS con guiones bajos (ej: DEFAULT_COLOR).
- Código dividido en una función principal (main) y un punto de entrada (if __name__ == "__main__":).

## Requisitos

- Python 3.10+
- Instalar dependencias, ejecutar en la raiz del proyecto: pip install -r requirements.txt

## Ejecución

Ejecutar desde la carpeta src: python main.py