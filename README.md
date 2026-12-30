# Face Vision Lab

Aplicación web de detección facial en tiempo real con malla facial (landmarks 3D), construida con FastAPI, OpenCV y MediaPipe. Procesa los frames en memoria y no los guarda en disco.

> **Nota profesional:** Por el momento el proyecto no cuenta con un demo online desplegado. Para probarlo en vivo, se instala y ejecuta en local.

## Vista previa

### Interfaz principal con puntos faciales

![Interfaz principal de Face Vision Lab con puntos faciales detectados en tiempo real](docs/screenshots/interfaz-principal.png)

### Detección facial con malla 3D

![Detección facial con malla facial 3D y métricas en vivo](docs/screenshots/deteccion-facial.png)

## Funcionalidades

- Detección facial en tiempo real desde la cámara del navegador.
- Malla facial activable y desactivable mediante un interruptor en la interfaz.
- Métricas en vivo: rostros detectados, FPS medidos, latencia de inferencia y resolución del frame procesado.
- Registro de actividad reciente con los eventos principales de la sesión.
- Procesamiento local en memoria, sin guardar imágenes ni frames en disco.

## Stack tecnológico

- **Python** (3.10–3.12)
- **FastAPI** y **Uvicorn** para la API y el servidor ASGI
- **OpenCV** para decodificar y convertir los frames
- **MediaPipe** (`Face Landmarker`) para la detección facial y los landmarks 3D
- **HTML/CSS/JS vanilla** con `getUserMedia` para capturar la cámara desde el navegador
- **pytest** y **httpx** para las pruebas de la API

## Estructura del proyecto

```text
face-vision-lab/
├── backend/
│   ├── download_model.py
│   ├── face_landmarker.py
│   └── main.py
├── docs/
│   └── screenshots/
│       ├── deteccion-facial.png
│       └── interfaz-principal.png
├── frontend/
│   ├── app.js
│   ├── index.html
│   └── styles.css
├── tests/
│   └── test_api.py
├── .gitignore
├── README.md
├── render.yaml
└── requirements.txt
```

El modelo `models/face_landmarker.task` se descarga automáticamente la primera vez que se inicia el servicio y no se versiona en el repositorio.

## Instalación y ejecución (Windows / PowerShell)

```powershell
git clone https://github.com/gian029/face-vision-lab.git
cd face-vision-lab
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```

Si PowerShell bloquea la activación del entorno virtual, ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentarlo.

Abre `http://127.0.0.1:8000` en el navegador, permite el acceso a la cámara y pulsa **Iniciar cámara**.

> **Tip:** En Windows solo una aplicación puede usar la webcam a la vez. Si aparece `Could not start video source`, cierra la app Cámara de Windows, Zoom o Discord antes de iniciar.

## Pruebas

```powershell
pytest
```

Las pruebas cubren el estado del servicio, la malla facial, los recursos estáticos y la validación de los frames enviados a `/api/detect`.

## Endpoints de la API

- `GET /api/health`: comprueba que el servicio está activo y responde `{"status": "ok", "service": "face-landmarker"}`.
- `POST /api/detect`: recibe un frame como campo multipart `file` (JPEG, PNG o WebP, máximo 8 MB) y devuelve las dimensiones del frame, los rostros detectados con sus landmarks, el número de rostros y el tiempo de procesamiento en milisegundos.
- `GET /api/mesh`: devuelve las conexiones de la malla facial que utiliza el frontend para dibujar el overlay.

## Autor

**Gianfranco Oré Jiménez** — [https://github.com/gian029](https://github.com/gian029)
