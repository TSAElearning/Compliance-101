"""
Guion de la voz del video (voz masculina, tono humano y puertorriqueño).

Cada línea tiene un identificador. make_video.py:
  - con --voz, genera cada línea con la voz es-PR-VictorNeural
    (voz masculina de Puerto Rico; requiere internet), y
  - ajusta la duración de cada toma del video al largo real de su línea.

También puede usar grabaciones propias: guarde cada línea como
preview/voz/<id>.mp3 (por ejemplo, preview/voz/c3a.mp3) y vuelva a generar
el video sin --voz.

Los números se escriben en letras para que la voz los pronuncie bien.
"""

VOICE = "es-PR-VictorNeural"
RATE = "-6%"     # un poco más pausado que lo normal, para que suene natural
PITCH = "-2Hz"

LINES = {
    # Apertura
    "intro": "¡Saludos! Bienvenidos a la Ruta de Cumplimiento ciento uno: un recorrido por las agencias de Puerto Rico.",
    # 1. La portada
    "ch1": "Capítulo uno: la portada.",
    "c1a": "Aquí arranca todo. La portada te presenta el curso y lo que vas a lograr.",
    "c1b": "Para empezar, dale a «Comenzar».",
    # 2. Cómo empezar
    "ch2": "Capítulo dos: cómo empezar.",
    "c2a": "Antes de salir a la carretera, la aplicación te explica en cinco pasos cómo completar el recorrido.",
    "c2b": "Y aquí tienes los controles, por si prefieres usar el teclado.",
    "c2c": "Cuando estés listo, dale a «¡Vamos al mapa!».",
    # 3. El mapa
    "ch3": "Capítulo tres: el mapa de Puerto Rico.",
    "c3a": "Esta es nuestra isla. Cada edificio representa una agencia de gobierno, en un pueblo distinto.",
    "c3b": "Pasa el ratón por encima de un edificio y verás la agencia, su tema y la insignia que te puedes ganar.",
    "c3c": "El mapa tiene de todo: los ríos, los lagos, la Cordillera Central y nuestros pueblos.",
    "c3d": "Y no nos olvidamos de Isla de Mona, que aparece aquí en su recuadro.",
    "c3e": "Aquí arriba vas a ver tus puntos, tu nivel y cuántas agencias has visitado.",
    "c3f": "Vamos a empezar por el Departamento de Hacienda, en San Juan.",
    # 4. Departamento de Aprendizaje
    "ch4": "Capítulo cuatro: el Departamento de Aprendizaje.",
    "c4a": "Cada agencia tiene su propio Departamento de Aprendizaje, con un tema distinto.",
    "c4b": "Lee la lección con calma…",
    "c4c": "…y fíjate en el punto clave, que resume la idea principal.",
    "c4d": "Estos circulitos de arriba te dicen por dónde vas.",
    "c4e": "Para seguir, dale a «Siguiente».",
    # 5. Preguntas de repaso
    "ch5": "Capítulo cinco: preguntas de repaso.",
    "c5a": "Ahora, a practicar. Lee la situación y escoge la mejor respuesta.",
    "c5b": "¡Correcto! Y enseguida te explica por qué.",
    "c5c": "Y si te equivocas, no pasa nada: te enseña la respuesta correcta y la razón.",
    # 6. Insignias y puntos
    "ch6": "Capítulo seis: insignias y puntos.",
    "c6a": "¡Wepa! Completaste la agencia y te ganaste su insignia.",
    "c6b": "Tus puntos se guardan automáticamente.",
    "c6c": "Y en el mapa, la agencia completada aparece con su marca verde.",
    # 7. El certificado
    "ch7": "Capítulo siete: el certificado.",
    "c7a": "Cuando completes las ocho agencias, en el orden que quieras, se desbloquea tu certificado.",
    "c7b": "Ahí aparecen tus puntos, tu nivel y las ocho insignias que te ganaste.",
    # Cierre
    "outro": "¡Y eso es todo! Ahora te toca a ti. Dale la vuelta a la isla y gánate tu certificado. ¡Nos vemos en la ruta!",
}
