import cv2  # Importar OpenCV, visión por computador

def main():
    # OpenCV trae clasificadores pre-entrenados (Haar Cascades)
    # Haar Cascade es un algoritmo clásico que detecta patrones en imágenes (caras, ojos, etc)
    # En este caso cargamos el clasificador de caras frontales
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    # Abre la cámara. El "0" significa la camara por defecto, normalmente la webcam integrada
    # OpenCV utiliza los drivers del sistema operativo para conectarse a la cámara, no VS Code
    # VS Code solo ejecuta el programa, y el programa pide al sistema la cámara
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("No se pudo abrir la cámara")
        return

    # Color inicial del rectángulo en verde
    color = (0, 255, 0)

    while True:
        # Leer un frame (una imagen) de la cámara
        ret, frame = cap.read()
        if not ret:
            break  # si falla, salimos del bucle

        # Convertir la imagen a escala de grises, lo lee mejor
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detectar las caras con haar cascade, no es como pytorch porque no son redes neuronales que comparen
        # rasgos ni expresiones, solo escalas de grises aunque este entrenado tambien (haar cascade es antiguo)
        # "1.3" es el factor de escala: reduce la imagen en pasos para detectar caras de distintos tamaños
        # "5" es el número mínimo de vecinos para que algo se considere cara
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # Dibujamos un rectángulo alrededor de cada cara detectada
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

        # Mostramos la ventana llamada "Face Detection Simple"
        cv2.imshow("Face Detection Simple", frame)

        # Leemos el teclado
        key = cv2.waitKey(30) & 0xFF

        if key == ord("q"):
            # ord("q") devuelve el código ASCII de la letra q
            # Si el usuario pulsa "q", salimos del bucle
            break
        elif key == 32:
            # 32 es el código ASCII de la barra espaciadora
            # Si el usuario pulsa espacio, cambiamos el color del rectángulo
            if color == (0, 255, 0):
                color = (0, 0, 255)  # rojo
            else:
                color = (0, 255, 0)  # verde

    # Al salir del bucle, se libera la cámara y se cierra la conexión entre OpenCV y el driver de la webcam
    cap.release()

    # Cerrar todas las ventanas de OpenCV que se hayan abierto
    cv2.destroyAllWindows()


# Esto significa: solo ejecuta la función main() si este archivo se ejecuta directamente
# Si se importa este archivo desde otro, no se ejecutaría automáticamente
if __name__ == "__main__":
    main()