# Face Detection Demo

A simple real-time face detection demo built with **Python** and **OpenCV**.

The goal of this project is to practise Python basics, OpenCV usage, project structure and clean code conventions through a small computer vision example.

## What it does

- Opens the computer webcam.
- Detects faces in real time using OpenCV's Haar Cascade classifier.
- Draws a rectangle around each detected face.
- Press `Space` to switch the rectangle colour between green and red.
- Press `Q` to close the application.

## Technologies used

- Python
- OpenCV
- Haar Cascade classifier

## Good practices followed

This project follows basic Python conventions inspired by **PEP 8**:

- 4-space indentation.
- `snake_case` for variables and functions.
- `CamelCase` for classes.
- `UPPER_CASE` for constants.
- Code organised around a `main()` function.
- Standard Python entry point using:

```python
if __name__ == "__main__":
    main()
```

## Requirements

- Python 3.10 or higher
- Webcam access

Install the project dependencies from the project root:

```bash
pip install -r requirements.txt
```

## How to run

Run the application from the `src` folder:

```bash
python main.py
```

## Notes

This is a learning project created to practise Python and OpenCV fundamentals. It is intentionally simple and focused on readability, basic structure and experimentation.
