"""
Ruta de Cumplimiento 101 - Recorrido por las agencias de Puerto Rico
------------------------------------------------------------------
Contenido del curso. Edite aquí los textos, preguntas y respuestas. La
aplicación del mapa (pr_compliance_map.py) lee todo desde este archivo.

Cada agencia es un edificio de gobierno simulado en el mapa. Al hacer clic
se abre su Departamento de Aprendizaje: 3 lecciones cortas + 2 preguntas de
repaso, y luego una insignia.

NOTA DE PRODUCCIÓN: los nombres de las agencias se usan para ambientar una
simulación de adiestramiento. Los escenarios, políticas, canales de reporte
y respuestas deben ser revisados y aprobados por expertos en la materia
antes de publicarse.
"""

COURSE = {
    "title": "Ruta de Cumplimiento 101",
    "subtitle": "Recorrido por las agencias de Puerto Rico",
    "tagline": "Decisiones responsables en el trabajo",
    "intro": (
        "Explore el mapa de Puerto Rico. Cada edificio representa una agencia "
        "de gobierno simulada. Seleccione una para entrar a su Departamento de "
        "Aprendizaje, complete las lecciones y el repaso, y gane la insignia "
        "de la agencia. Visite las ocho para obtener su certificado."
    ),
    # Pasos de la pantalla "Cómo empezar".
    "how_to": [
        ("Explore el mapa",
         "Pase el ratón sobre un edificio para ver la agencia, su tema y la insignia que puede ganar."),
        ("Entre a una agencia",
         "Haga clic en el edificio (o presione su número del 1 al 8) para entrar a su Departamento de Aprendizaje."),
        ("Aprenda y conteste",
         "Lea las 3 lecciones y conteste las 2 preguntas de repaso. Verá la respuesta correcta y una explicación al instante."),
        ("Gane insignias y puntos",
         "Cada agencia completada le da una insignia y puntos. Su progreso se guarda automáticamente."),
        ("Obtenga su certificado",
         "Complete las ocho agencias en el orden que prefiera para desbloquear su certificado."),
    ],
    "keys": [
        ("Ratón", "señalar y hacer clic"),
        ("1 - 8", "abrir una agencia desde el mapa"),
        ("Enter / →", "siguiente paso"),
        ("←", "paso anterior"),
        ("1 - 4", "contestar una pregunta"),
        ("H", "ver estas instrucciones"),
        ("Esc", "regresar"),
    ],
    # Puntos: completar las lecciones + cada respuesta correcta.
    "points_lessons": 40,
    "points_per_correct": 30,
    "levels": [
        (0, "Navegante en adiestramiento"),
        (150, "Explorador de la ruta"),
        (350, "Especialista de control"),
        (550, "Guía de cumplimiento"),
        (750, "Guardián de la integridad"),
    ],
}

AGENCIES = [
    # ──────────────────────────────── 1 ────────────────────────────────
    {
        "id": "hacienda",
        "short": "Hacienda",
        "name": "Departamento de Hacienda",
        "city": "San Juan",
        "lonlat": (-66.09, 18.43),
        "color": (22, 128, 74),
        "topic": "Integridad financiera y registros exactos",
        "badge": "Guardián de los libros",
        "lessons": [
            {
                "title": "Cada registro cuenta una historia",
                "text": "Las facturas, hojas de asistencia, informes de gastos y aprobaciones de pago son registros oficiales. Deben estar completos, ser exactos y hacerse cuando ocurre la actividad: nunca con fecha anterior, redondeados hacia arriba ni \"arreglados después\".",
                "tip": "Si un registro no refleja lo que realmente pasó, no es un asunto de papeleo. Es un asunto de cumplimiento.",
            },
            {
                "title": "Separación de funciones",
                "text": "Ninguna persona debe solicitar, aprobar y pagar la misma transacción. Dividir estos pasos protege los fondos públicos y lo protege a usted de sospechas si algo sale mal.",
                "tip": "Los controles no son desconfianza. Son la forma de ganarse la confianza.",
            },
            {
                "title": "Señales de alerta en los números",
                "text": "Esté atento a compras divididas para quedar justo por debajo del límite de aprobación, pagos a suplidores desconocidos, recibos que faltan o presión para \"mover dinero\" antes de una fecha límite.",
                "tip": "Haga una pausa, pregunte y documente. Luego plantee la preocupación por el canal correcto.",
            },
        ],
        "quiz": [
            {
                "q": "Su supervisor le pide fechar una orden de compra con el mes pasado para que entre en un presupuesto anterior. ¿Qué debe hacer?",
                "options": [
                    "Hacerlo. La compra se planificó el mes pasado de todos modos.",
                    "Explicar que los registros deben tener la fecha real y plantear la preocupación si la presión continúa.",
                    "Ponerle la fecha de hoy y dejar el monto en blanco.",
                    "Pedirle a un compañero que la firme.",
                ],
                "answer": 1,
                "feedback": "Los registros deben mostrar lo que realmente ocurrió y cuándo. Poner una fecha anterior falsea el registro, aunque la intención parezca inofensiva.",
            },
            {
                "q": "¿Cuál de estas situaciones es una señal de alerta de posible fraude?",
                "options": [
                    "Una factura de un suplidor que coincide con el contrato firmado.",
                    "Varias compras de $4,900 al mismo suplidor cuando el límite de aprobación es $5,000.",
                    "Un recibo adjunto a un gasto de viaje.",
                    "Un pago aprobado por dos personas diferentes.",
                ],
                "answer": 1,
                "feedback": "Dividir compras para quedar por debajo del límite de aprobación es una forma clásica de evadir los controles.",
            },
        ],
    },
    # ──────────────────────────────── 2 ────────────────────────────────
    {
        "id": "etica",
        "short": "Ética",
        "name": "Oficina de Ética Gubernamental",
        "city": "Caguas",
        "lonlat": (-66.04, 18.23),
        "color": (122, 72, 170),
        "topic": "Conflictos de interés",
        "badge": "Brújula de integridad",
        "lessons": [
            {
                "title": "¿Qué es un conflicto de interés?",
                "text": "Un conflicto de interés ocurre cuando un interés personal (familia, amistades, finanzas o un trabajo externo) podría influir en sus decisiones oficiales, o aparentar que influye.",
                "tip": "Los conflictos son comunes. El problema es ocultarlos.",
            },
            {
                "title": "La apariencia importa",
                "text": "Aunque usted actúe de forma justa, una situación que parece parcial afecta la confianza del público. Si una persona razonable podría dudar de su objetividad, trátelo como un posible conflicto.",
                "tip": "Pregúntese: ¿cómo se vería esto en el periódico de mañana?",
            },
            {
                "title": "Divulgue y apártese",
                "text": "Lo correcto suele ser sencillo: divulgue la relación a tiempo, siga el proceso de divulgación de su agencia y apártese de la decisión hasta recibir orientación.",
                "tip": "Divulgar protege el proceso y lo protege a usted.",
            },
        ],
        "quiz": [
            {
                "q": "La compañía de su primo presenta una propuesta en un contrato que usted está evaluando. ¿Cuál es el mejor primer paso?",
                "options": [
                    "Evaluar la propuesta de forma justa y no decir nada.",
                    "Divulgar la relación y pedir que lo saquen de la evaluación.",
                    "Darle una puntuación más baja para no parecer parcial.",
                    "Contarle a su primo cómo se comparan las otras propuestas.",
                ],
                "answer": 1,
                "feedback": "Divulgar y apartarse protege el proceso y a usted. Ajustar puntuaciones o compartir información empeoraría la situación.",
            },
            {
                "q": "¿Cuál de estas situaciones podría ser un conflicto de interés?",
                "options": [
                    "Ser voluntario en una actividad comunitaria el fin de semana.",
                    "Tener un trabajo adicional con una compañía que su unidad regula.",
                    "Tomar un curso en línea en su tiempo libre.",
                    "Leer noticias de la industria.",
                ],
                "answer": 1,
                "feedback": "Trabajar para una entidad que su agencia supervisa puede influir en sus decisiones, o aparentarlo. Divúlguelo y solicite autorización.",
            },
        ],
    },
    # ──────────────────────────────── 3 ────────────────────────────────
    {
        "id": "salud",
        "short": "Salud",
        "name": "Departamento de Salud",
        "city": "Ponce",
        "lonlat": (-66.61, 18.03),
        "color": (210, 58, 82),
        "topic": "Privacidad e información confidencial",
        "badge": "Protector de la privacidad",
        "lessons": [
            {
                "title": "Solo lo necesario",
                "text": "Acceda únicamente a la información de salud y personal que necesita para hacer su trabajo. La curiosidad no es una razón de trabajo: buscar el expediente de un vecino, una celebridad o un familiar es una violación de la privacidad.",
                "tip": "Tener acceso no es lo mismo que tener permiso.",
            },
            {
                "title": "Protéjala en todo lugar",
                "text": "Bloquee su pantalla al levantarse, nunca comparta contraseñas, use sistemas aprobados para enviar datos sensitivos y no hable de casos en pasillos, ascensores ni redes sociales.",
                "tip": "La privacidad aplica al papel, a las pantallas y a las conversaciones.",
            },
            {
                "title": "Reporte incidentes rápido",
                "text": "Un correo enviado a la persona equivocada, un equipo perdido o un documento olvidado en la impresora pueden ser incidentes de privacidad. Repórtelos de inmediato para que se puedan contener.",
                "tip": "La rapidez limita el daño. Reporte primero.",
            },
        ],
        "quiz": [
            {
                "q": "Una amistad suya ingresa a una clínica a la que usted da apoyo y usted tiene acceso al sistema. ¿Puede revisar su expediente para ver cómo está?",
                "options": [
                    "Sí, porque ya tiene acceso.",
                    "Sí, siempre que no le cuente a nadie lo que vea.",
                    "No. El acceso es solo para las tareas del trabajo que lo requieren.",
                    "Solo fuera de horas laborables.",
                ],
                "answer": 2,
                "feedback": "El acceso se concede para tareas específicas. Ver un expediente por preocupación personal sigue siendo un acceso no autorizado.",
            },
            {
                "q": "Usted envía por correo el informe de un paciente a la dirección equivocada. ¿Qué hace?",
                "options": [
                    "Esperar que la persona lo borre.",
                    "Reportarlo de inmediato mediante el proceso de incidentes de su agencia.",
                    "Enviar otro correo pidiendo que lo ignoren y seguir adelante.",
                    "Esperar a ver si alguien se queja.",
                ],
                "answer": 1,
                "feedback": "Reportar a tiempo permite que el equipo de privacidad contenga el incidente y cumpla con cualquier obligación de notificación.",
            },
        ],
    },
    # ──────────────────────────────── 4 ────────────────────────────────
    {
        "id": "educacion",
        "short": "Educación",
        "name": "Departamento de Educación",
        "city": "Mayagüez",
        "lonlat": (-67.12, 18.20),
        "color": (232, 134, 26),
        "topic": "Regalos, favores y atenciones",
        "badge": "Mentor del juego limpio",
        "lessons": [
            {
                "title": "Por qué importan los regalos",
                "text": "Regalos, comidas, boletos y favores de personas que hacen negocios con su agencia pueden crear un sentido de obligación, o parecer una recompensa por una decisión.",
                "tip": "La pregunta no es \"¿cambiará mi decisión?\" sino \"¿podría parecer que la cambió?\"",
            },
            {
                "title": "Conozca las reglas antes de aceptar",
                "text": "Por lo general, a los empleados públicos se les prohíbe aceptar regalos relacionados con sus funciones oficiales. Si tiene dudas, rechace con cortesía y consulte las guías de ética de su agencia.",
                "tip": "Su contacto de ética prefiere contestar una pregunta a investigar un regalo.",
            },
            {
                "title": "Cómo decir que no con cortesía",
                "text": "\"Muchas gracias, pero nuestras normas no me permiten aceptarlo.\" Un rechazo claro y amable protege la relación y su integridad. Reporte las ofertas repetidas o que vengan con presión.",
                "tip": "Un \"no\" amable sigue siendo un \"no\".",
            },
        ],
        "quiz": [
            {
                "q": "Un suplidor de libros de texto que compite por un contrato le ofrece boletos para un concierto. ¿Cuál es la mejor respuesta?",
                "options": [
                    "Aceptarlos. El concierto no tiene nada que ver con los libros.",
                    "Aceptarlos y pagárselos después.",
                    "Rechazarlos con cortesía e informar a su supervisor o contacto de ética.",
                    "Dárselos a un compañero de trabajo.",
                ],
                "answer": 2,
                "feedback": "Una oferta de un licitador activo puede parecer un intento de influir en la decisión. Recházela y avise a su contacto de ética.",
            },
            {
                "q": "¿Cuál de estas afirmaciones es cierta?",
                "options": [
                    "Los regalos pequeños siempre están bien.",
                    "Un regalo puede crear un conflicto aunque no cambie su decisión.",
                    "Los regalos están bien si nadie se entera.",
                    "Solo el dinero en efectivo cuenta como regalo.",
                ],
                "answer": 1,
                "feedback": "La apariencia de influencia importa tanto como la influencia real. Favores, comidas y servicios también pueden ser regalos.",
            },
        ],
    },
    # ──────────────────────────────── 5 ────────────────────────────────
    {
        "id": "justicia",
        "short": "Justicia",
        "name": "Departamento de Justicia",
        "city": "Arecibo",
        "lonlat": (-66.72, 18.44),
        "color": (32, 64, 140),
        "topic": "Alzar la voz y no represalias",
        "badge": "Voz de la integridad",
        "lessons": [
            {
                "title": "Cuándo alzar la voz",
                "text": "Si ve algo que podría violar la ley, una política o las normas éticas, plantéelo. No necesita pruebas: una preocupación de buena fe es suficiente para iniciar la conversación.",
                "tip": "Buena fe significa que usted cree honestamente que puede haber un problema.",
            },
            {
                "title": "A dónde acudir",
                "text": "Hable con su supervisor, otro gerente, su oficial de cumplimiento o ética, recursos humanos o una línea de denuncias disponible. Si un canal no le parece seguro, use otro.",
                "tip": "Siempre hay más de una puerta.",
            },
            {
                "title": "No a las represalias",
                "text": "Se prohíben las represalias contra quien plantea una preocupación de buena fe. Ser excluido, reasignado o amenazado por hablar también debe reportarse.",
                "tip": "Proteger a quien habla es lo que hace posible hablar.",
            },
        ],
        "quiz": [
            {
                "q": "Sospecha, pero no puede probar, que un compañero está falsificando informes. ¿Qué debe hacer?",
                "options": [
                    "Reunir evidencia por su cuenta primero.",
                    "Quedarse callado hasta estar seguro.",
                    "Plantear la preocupación de buena fe por un canal apropiado.",
                    "Confrontar al compañero frente al equipo.",
                ],
                "answer": 2,
                "feedback": "No necesita pruebas. Investigar por su cuenta puede afectar el proceso; comparta lo que sabe con el canal correcto.",
            },
            {
                "q": "Después de reportar una preocupación, a una compañera la excluyen de las reuniones y le asignan peores turnos. Esto podría ser:",
                "options": [
                    "Cambios normales de horario.",
                    "Represalia que debe reportarse.",
                    "Aceptable, siempre que su salario siga igual.",
                    "Culpa de ella por haber reportado.",
                ],
                "answer": 1,
                "feedback": "Las represalias incluyen acciones sutiles como la exclusión o peores asignaciones, no solo despidos o recortes de salario.",
            },
        ],
    },
    # ──────────────────────────────── 6 ────────────────────────────────
    {
        "id": "trabajo",
        "short": "Trabajo",
        "name": "Departamento del Trabajo y Recursos Humanos",
        "city": "Humacao",
        "lonlat": (-65.84, 18.15),
        "color": (150, 96, 44),
        "topic": "Lugar de trabajo respetuoso y seguro",
        "badge": "Líder del puerto seguro",
        "lessons": [
            {
                "title": "El respeto es la norma",
                "text": "No se tolera el hostigamiento ni el discrimen por sexo, raza, religión, edad, impedimento, origen nacional u otras características protegidas, ya sea en persona, en línea o en actividades de trabajo.",
                "tip": "El impacto importa más que la intención.",
            },
            {
                "title": "La seguridad es trabajo de todos",
                "text": "Siga los procedimientos de seguridad, use el equipo de protección requerido y reporte riesgos, lesiones y casi-accidentes.",
                "tip": "Un casi-accidente hoy es una advertencia para mañana.",
            },
            {
                "title": "Actúe ante lo que ve",
                "text": "Si presencia una conducta irrespetuosa o un riesgo, puede intervenir de forma segura, apoyar a la persona afectada y reportarlo.",
                "tip": "El silencio puede parecer aprobación.",
            },
        ],
        "quiz": [
            {
                "q": "Un compañero hace chistes constantes sobre el acento de una colega, y ella se ve incómoda. ¿Cuál es la mejor respuesta?",
                "options": [
                    "Ignorarlo. Es solo humor.",
                    "Reírse también para no quedar fuera.",
                    "Decir algo o reportarlo. La conducta podría ser hostigamiento.",
                    "Decirle a la colega que no sea tan sensible.",
                ],
                "answer": 2,
                "feedback": "Los chistes repetidos sobre el origen o el acento de alguien pueden crear un ambiente hostil. Hablar o reportar ayuda a detenerlo.",
            },
            {
                "q": "Casi se resbala con un salidero en un almacén, pero no se cae. ¿Qué debe hacer?",
                "options": [
                    "Nada. Nadie se lastimó.",
                    "Reportar el riesgo para que lo arreglen.",
                    "Ponerle una caja encima.",
                    "Mencionarlo en la evaluación del próximo año.",
                ],
                "answer": 1,
                "feedback": "Los casi-accidentes se reportan para corregir el riesgo antes de que alguien se lastime.",
            },
        ],
    },
    # ──────────────────────────────── 7 ────────────────────────────────
    {
        "id": "contralor",
        "short": "Contralor",
        "name": "Oficina del Contralor",
        "city": "Aguadilla",
        "lonlat": (-67.12, 18.42),
        "color": (14, 128, 160),
        "topic": "Compras y anticorrupción",
        "badge": "Auditor de la confianza pública",
        "lessons": [
            {
                "title": "Dinero público, confianza pública",
                "text": "Toda compra con fondos públicos debe seguir el proceso de compras aprobado: competencia justa, decisiones documentadas y las aprobaciones correctas.",
                "tip": "Los atajos en las compras se convierten en hallazgos de auditoría.",
            },
            {
                "title": "El soborno tiene muchas caras",
                "text": "Dinero en efectivo, comisiones ilegales, \"honorarios de consultoría\", empleos para familiares o favores a cambio de una decisión de contrato son formas de corrupción. Ofrecerlos, pedirlos o aceptarlos está prohibido.",
                "tip": "Si se lo ofrecen por su puesto, se trata de su puesto.",
            },
            {
                "title": "Esté listo para la auditoría",
                "text": "Mantenga expedientes completos: cotizaciones, evaluaciones, aprobaciones y contratos. Si un auditor no puede seguir el rastro de una decisión, la decisión no se puede defender.",
                "tip": "Documente sobre la marcha, no cuando llame el auditor.",
            },
        ],
        "quiz": [
            {
                "q": "Un contratista sugiere pagarle \"honorarios de consultoría\" a su hermano si gana la subasta. Esto es:",
                "options": [
                    "Una práctica de negocios normal.",
                    "Un posible soborno que debe rechazarse y reportarse.",
                    "Aceptable si su hermano realmente es consultor.",
                    "Aceptable una vez se firme el contrato.",
                ],
                "answer": 1,
                "feedback": "Un beneficio para un familiar a cambio de una decisión de contrato es una comisión ilegal. Recházelo y repórtelo.",
            },
            {
                "q": "¿Por qué mantener expedientes de compras completos?",
                "options": [
                    "Para demostrar a los auditores que la decisión fue justa y debidamente aprobada.",
                    "Porque el papel es barato.",
                    "Es opcional cuando la fecha límite está cerca.",
                    "Solo los contratos grandes necesitan registros.",
                ],
                "answer": 0,
                "feedback": "Los expedientes completos permiten que cualquiera siga el rastro de la decisión y confirme que fue justa.",
            },
        ],
    },
    # ──────────────────────────────── 8 ────────────────────────────────
    {
        "id": "tecnologia",
        "short": "PRITS",
        "name": "Servicio de Innovación y Tecnología",
        "city": "Guayama",
        "lonlat": (-66.11, 17.99),
        "color": (88, 96, 220),
        "topic": "Ciberseguridad y protección de datos",
        "badge": "Centinela cibernético",
        "lessons": [
            {
                "title": "Identifique el phishing",
                "text": "Los correos de phishing crean urgencia, se hacen pasar por remitentes de confianza y lo empujan a abrir enlaces o archivos, o a compartir sus credenciales. Verifique el remitente, pase el ratón sobre el enlace antes de hacer clic y confirme por otro medio.",
                "tip": "La urgencia es la herramienta favorita del atacante.",
            },
            {
                "title": "Buenos hábitos de acceso",
                "text": "Use frases de contraseña únicas, active la autenticación de múltiples factores y nunca comparta cuentas.",
                "tip": "Su usuario es su firma en cada sistema que usa.",
            },
            {
                "title": "Use herramientas aprobadas",
                "text": "Guarde y comparta los datos del gobierno solo en sistemas aprobados. El correo personal, las memorias USB y las aplicaciones no aprobadas pueden exponer información sensitiva.",
                "tip": "Conveniente no es lo mismo que aprobado.",
            },
        ],
        "quiz": [
            {
                "q": "Un correo urgente \"de Sistemas de Información\" le pide confirmar su contraseña mediante un enlace. ¿Qué hace?",
                "options": [
                    "Hacer clic rápido para que no le bloqueen la cuenta.",
                    "Responder con su contraseña.",
                    "No hacer clic y reportarlo como phishing por el proceso aprobado.",
                    "Reenviarlo a sus compañeros para advertirles.",
                ],
                "answer": 2,
                "feedback": "El área de tecnología nunca le pedirá su contraseña. Reportarlo permite bloquearlo para todos; reenviarlo puede propagarlo.",
            },
            {
                "q": "¿Dónde debe guardar una hoja de cálculo con datos personales de ciudadanos?",
                "options": [
                    "En su nube personal.",
                    "En una memoria USB para trabajar desde la casa.",
                    "En un sistema aprobado por la agencia y con control de acceso.",
                    "Enviársela a su propio correo.",
                ],
                "answer": 2,
                "feedback": "Los sistemas aprobados tienen los controles de acceso, respaldos y monitoreo que las herramientas personales no tienen.",
            },
        ],
    },
]
