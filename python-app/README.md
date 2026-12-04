# Ruta de Cumplimiento 101: Recorrido por las agencias de Puerto Rico

Versión interactiva de escritorio del curso. Un mapa de Puerto Rico muestra
ocho agencias de gobierno simuladas. Haga clic en un edificio para entrar al
**Departamento de Aprendizaje** de esa agencia: tres lecciones cortas, dos
preguntas de repaso y una insignia. Visite las ocho para obtener el
certificado.

▶️ [Ver el video final](preview/ruta-de-cumplimiento-101.mp4) (MP4 1920×1080, con capítulos, transiciones y acercamientos).

### Video con voz (voz masculina puertorriqueña)
El guion de la voz está en `preview/narracion.py` y usa la voz
`es-PR-VictorNeural` (masculina, de Puerto Rico). Para generar la voz y el
video, en una computadora con internet:
```bash
pip install pygame edge-tts
python preview/make_video.py --voz
```
Cada toma del video dura lo que dura su línea de voz. Si prefiere un
locutor real, grabe cada línea como `preview/voz/<id>.mp3` siguiendo
`preview/guion_voz.txt` (tiene los tiempos) y ejecute
`python preview/make_video.py` sin `--voz`. Requiere ffmpeg.

![Mapa](screenshots/map.png)
![Departamento de Aprendizaje](screenshots/learning-department.png)

## Cómo empezar

### 1. Instale Python (una sola vez)
- **Windows:** descargue Python 3 desde <https://www.python.org/downloads/>.
  Durante la instalación, marque la casilla **"Add Python to PATH"**.
- **Mac:** descargue Python 3 desde <https://www.python.org/downloads/>.
- Para confirmar, abra una terminal (en Windows: *Símbolo del sistema* o
  *PowerShell*; en Mac: *Terminal*) y escriba:
  ```bash
  python --version
  ```
  En Mac, si no funciona, use `python3` en lugar de `python` en todos los pasos.

### 2. Descargue el proyecto
En GitHub, presione **Code → Download ZIP** y descomprima el archivo, o use:
```bash
git clone https://github.com/TSAElearning/Compliance-101.git
```

### 3. Instale pygame (una sola vez)
Desde la terminal, entre a la carpeta `python-app` e instale la dependencia:
```bash
cd Compliance-101/python-app
pip install -r requirements.txt
```
(En Mac: `pip3 install -r requirements.txt`.)

### 4. Abra la aplicación
```bash
python pr_compliance_map.py
```
(En Mac: `python3 pr_compliance_map.py`.)

### 5. Dentro de la aplicación
1. En la portada, presione **Comenzar**.
2. Lea la pantalla **Cómo empezar** y presione **¡Vamos al mapa!**
3. Señale un edificio para ver la agencia y haga clic para entrar.
4. Lea las 3 lecciones y conteste las 2 preguntas de repaso.
5. Gane la insignia y regrese al mapa. Complete las ocho agencias, en el orden
   que prefiera, para ver su certificado.

Puede volver a ver las instrucciones en cualquier momento con el botón
**Cómo empezar** del mapa o con la tecla **H**.

![Cómo empezar](screenshots/como-empezar.png)

## Agencias en el mapa
| # | Agencia | Ciudad | Tema del Departamento de Aprendizaje |
|---|---------|--------|--------------------------------------|
| 1 | Departamento de Hacienda | San Juan | Integridad financiera y registros exactos |
| 2 | Oficina de Ética Gubernamental | Caguas | Conflictos de interés |
| 3 | Departamento de Salud | Ponce | Privacidad e información confidencial |
| 4 | Departamento de Educación | Mayagüez | Regalos, favores y atenciones |
| 5 | Departamento de Justicia | Arecibo | Alzar la voz y no represalias |
| 6 | Departamento del Trabajo y Recursos Humanos | Humacao | Lugar de trabajo respetuoso y seguro |
| 7 | Oficina del Contralor | Aguadilla | Compras y anticorrupción |
| 8 | Servicio de Innovación y Tecnología | Guayama | Ciberseguridad y protección de datos |

## Controles
| Tecla | Acción |
|-------|--------|
| Ratón | señalar y hacer clic en edificios y botones |
| 1 - 8 | abrir una agencia desde el mapa |
| Enter / → | siguiente paso |
| ← | paso anterior |
| 1 - 4 | contestar una pregunta de repaso |
| H | ver las instrucciones |
| Esc | regresar (departamento → mapa → portada → salir) |

## Editar el contenido
Todos los textos, preguntas, respuestas, insignias, posiciones en el mapa y
colores están en `agencies.py`. Si cambia o añade una agencia allí, el mapa la
muestra automáticamente (las teclas numéricas cubren las primeras ocho).

El progreso y los puntos se guardan en `progress.json`, junto a la
aplicación. Para empezar de nuevo, use **Reiniciar progreso** en el mapa o
borre ese archivo.

## Problemas comunes
- **"python no se reconoce como comando"** (Windows): reinstale Python y
  marque **"Add Python to PATH"**, o use `py pr_compliance_map.py`.
- **"No module named pygame"**: repita el paso 3 con el mismo comando de
  Python que usa para abrir la aplicación (por ejemplo,
  `python -m pip install pygame`).
- **La ventana no cabe en la pantalla**: puede cambiar su tamaño; el
  contenido se ajusta.

> Nota de producción: esta es una simulación de adiestramiento. Los
> escenarios, políticas, canales de reporte y respuestas deben ser revisados
> y aprobados por expertos en la materia antes de publicarse.
