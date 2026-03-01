Cerebro Digital (Kelea)
HackUDC 2026 | Creado por Pablo Barreiro Corral & Bruno Vázquez Jorge

Cerebro Digital es una aplicación diseñada para actuar como un "segundo cerebro". Te permite guardar ideas al instante —ya sea escribiendo o hablando— y utiliza Inteligencia Artificial para entender y organizar automáticamente todo ese caos. Está construida en Python, combinando la privacidad y velocidad de guardar los datos en tu propio ordenador.

Nuestro Objetivo
El cerebro humano es una máquina excelente para generar ideas, pero un disco duro pésimo para almacenarlas. Las aplicaciones de notas tradicionales fallan en un punto crítico: la fricción de captura. Te obligan a elegir carpetas, etiquetas y formatos en el mismo momento en que tienes una idea, rompiendo tu flujo de trabajo y convirtiendo la app en un cementerio de notas desordenadas.

Nuestro objetivo con Cerebro Digital es separar la "creación" de la "organización". Construimos un espacio donde el usuario simplemente vuelca sus pensamientos (escribiendo o hablando) en milisegundos y se olvida. A posteriori, la Inteligencia Artificial se encarga de leer, comprender, agrupar y estructurar todo ese caos en documentos limpios y listos para usar.

Características Principales
Captura Multimodal (Texto y Voz): Introduce ideas tecleando o hablando. El audio se procesa in-memory (sin guardar archivos temporales en el disco duro) y se transcribe al instante utilizando el modelo whisper-large-v3.

Motor Híbrido de Clasificación: No dejamos que la IA haga lo que quiera. Combinamos filtros deterministas en Python (para aislar de forma segura notas urgentes) con un LLM (llama-3.1-8b-instant).

Ingeniería de Prompts Inversa: Para evitar que la IA duplique notas o invente datos (alucinaciones), le obligamos a estructurar su respuesta en un JSON estricto donde la clave es el ID único de la nota. Resultado: 0% de pérdida de datos.

Diseño "Estudio Nocturno Premium": Interfaz web inyectada con CSS personalizado para superar las limitaciones de Streamlit. Diseño oscuro, minimalista, con patrón Master-Detail y flujos Opt-in para una experiencia de usuario de alta gama.

Soberanía del Dato: Tus notas se guardan en una base de datos SQLite local y se exportan como archivos Markdown (.md), el estándar de la industria, 100% compatibles con herramientas como Obsidian o Notion.

🛠️ Stack Tecnológico
Frontend & Enrutamiento: Python + Streamlit (SPA con CSS custom)

Base de Datos: SQLite3 (Local, serverless, latencia cero)

Inteligencia Artificial: API de Groq

Modelos: Whisper V3 (Voz a texto) & Llama 3.1 8B (Análisis semántico)
