import streamlit as st
import sqlite3
from datetime import datetime
import os
import pandas as pd
import json
from groq import Groq

os.environ["GROQ_API_KEY"] = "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"

def conectar_db():
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_db = os.path.join(directorio_actual, "cerebro_digital.db")
    
    conexion = sqlite3.connect(ruta_db)
    cursor = conexion.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inbox (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contenido TEXT NOT NULL,
            tipo TEXT,
            fecha TEXT,
            estado TEXT DEFAULT 'pendiente'
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historial_procesados (
            id_historial INTEGER PRIMARY KEY AUTOINCREMENT,
            id_nota_original INTEGER,
            contenido TEXT,
            tipo TEXT,
            tema_asignado TEXT,
            fecha_procesado TEXT
        )
    ''')
    
    conexion.commit()
    return conexion

def guardar_nota(contenido, tipo):
    conexion = conectar_db()
    cursor = conexion.cursor()
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO inbox (contenido, tipo, fecha, estado)
        VALUES (?, ?, ?, 'pendiente')
    ''', (contenido, tipo, fecha_actual))
    conexion.commit()
    conexion.close()

st.set_page_config(page_title="Digital Brain", page_icon="🧠", layout="centered")


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Fondo y texto base: Sofisticación oscura */
.stApp {
    background-color: #0D0F12 !important;
    color: #F8F9FA !important;
    font-family: 'Inter', sans-serif !important;
}

.block-container {
    padding-top: 2rem !important;
    max-width: 750px !important;
}

/* Tipografía crisp y estructurada */
h1, h2, h3 {
    font-weight: 800 !important;
    letter-spacing: -0.05em !important;
    color: #F8F9FA !important;
}

stDivider {
    border-color: rgba(255, 255, 255, 0.06) !important;
}

/* Botones estilo "Slab" minimalistas */
div[data-testid="stButton"] > button {
    border-radius: 4px !important; /* Casi cuadrado, muy sólido */
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    transition: all 0.15s ease-in-out !important;
    font-weight: 600 !important;
    background-color: transparent !important;
    color: #9DA5B4 !important; /* Gris frío sutil */
    text-transform: uppercase;
    font-size: 0.8rem !important;
    letter-spacing: 0.1em;
    box-shadow: none !important;
}

div[data-testid="stButton"] > button:hover {
    border-color: rgba(255, 255, 255, 0.3) !important;
    color: #F8F9FA !important;
    background-color: rgba(255, 255, 255, 0.03) !important;
}

/* El ROJO Carmesí profundo para URGENTE */
div[data-testid="stButton"] button[kind="primary"] {
    background-color: transparent !important;
    color: #DC2626 !important; /* Carmesí oscuro */
    border: 1px solid rgba(220, 38, 38, 0.3) !important;
}

div[data-testid="stButton"] button[kind="primary"]:hover {
    background-color: rgba(220, 38, 38, 0.05) !important;
    border-color: #DC2626 !important;
}

/* Inputs oscuros e integrados */
div[data-baseweb="input"] > div, 
div[data-baseweb="textarea"] > div, 
div[data-baseweb="select"] > div {
    border-radius: 4px !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    background-color: #14171C !important; /* Un gris un pelín más claro que el fondo */
    color: #F8F9FA !important;
    box-shadow: none !important;
}

div[data-baseweb="input"] > div:focus-within, 
div[data-baseweb="textarea"] > div:focus-within {
    border-color: rgba(255, 255, 255, 0.3) !important;
}

/* Tabs minimalistas */
button[data-baseweb="tab"] {
    background-color: transparent !important;
    color: #9DA5B4 !important;
    font-weight: 500 !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: #F8F9FA !important;
    border-bottom-color: #F8F9FA !important;
}

/* Badge del Inbox: Minimalismo absoluto */
.inbox-badge {
    display: inline-block;
    border: 1px solid rgba(255, 255, 255, 0.1);
    background-color: #14171C;
    color: #F8F9FA !important;
    padding: 6px 20px;
    border-radius: 4px;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: 0.05em;
}

/* Checkboxes y contenedores de notas */
div[data-testid="stCheckbox"] {
    background-color: #14171C;
    padding: 10px;
    border-radius: 4px;
    margin-bottom: 4px;
    border: 1px solid rgba(255, 255, 255, 0.04);
}
</style>
""", unsafe_allow_html=True)

if 'pantalla_actual' not in st.session_state:
    st.session_state['pantalla_actual'] = "inicio"

def cambiar_pantalla(nueva_pantalla):
    st.session_state['pantalla_actual'] = nueva_pantalla

pantalla_segura = st.session_state.get('pantalla_actual', 'inicio')

if pantalla_segura == "inicio":
    
    # Título con fuerza, weight 800
    st.markdown("<h1 style='text-align: center; font-size: 4rem; font-weight: 800; margin-bottom: 60px;'>Cerebro Digital</h1>", unsafe_allow_html=True)
    
    st.markdown("""
        <div style='position: fixed; bottom: 15px; right: 20px; color: #555; font-size: 11px; z-index: 100;'>
            Pablo Barreiro Corral & Bruno Vázquez Jorge
        </div>
    """, unsafe_allow_html=True)

    # Estilos específicos para botones de inicio (alturas)
    st.markdown("""
    <style>
    div[data-testid="stButton"] button:nth-of-type(1),
    div[data-testid="stButton"] button:nth-of-type(2) {
        height: 110px; 
    }
    div[data-testid="stButton"] button:nth-of-type(3),
    div[data-testid="stButton"] button:nth-of-type(4) {
        height: 55px;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        st.button("📝 Nueva captura", on_click=cambiar_pantalla, args=("captura",), use_container_width=True)
    with col2:
        st.button("✨ Procesar bandeja", on_click=cambiar_pantalla, args=("procesado",), use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col3, col4 = st.columns(2, gap="small")
    with col3:
        st.button("🔍 Buscar en notas", on_click=cambiar_pantalla, args=("buscador",), use_container_width=True)
    with col4:
        st.button("🗄️ Historial", on_click=cambiar_pantalla, args=("archivo",), use_container_width=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.divider()
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    cursor.execute("SELECT COUNT(*) FROM inbox WHERE estado='pendiente'")
    total = cursor.fetchone()[0]
    conexion.close()
    
    st.markdown(f"""
        <div style='text-align: center;'>
            <p style='color: #888; font-size: 12px; margin-bottom: 8px; font-weight: 600; letter-spacing: 0.1em;'>ESTADO DEL INBOX</p>
            <span class='inbox-badge'>{total} PENDIENTES</span>
        </div>
    """, unsafe_allow_html=True)

elif pantalla_segura == "captura":
    st.button("⬅ Volver", on_click=cambiar_pantalla, args=("inicio",))
    st.header("📥 Captura rápida")
    
    tab_texto, tab_audio = st.tabs(["Texto", "Audio"])
    
    with tab_texto:
        with st.form("form_captura", clear_on_submit=True):
            nota_usuario = st.text_area("", placeholder="Vuelca tus ideas aquí...", height=150, label_visibility="collapsed")
            tipo_nota = st.selectbox("Clasificación preliminar:", ["URGENTE", "Anotación", "Enlace", "Música", "Tarea", "Entretenimiento"])
            st.markdown("<br>", unsafe_allow_html=True)
            if st.form_submit_button("Guardar en bandeja"):
                if nota_usuario.strip() != "":
                    guardar_nota(nota_usuario, tipo_nota)
                    st.success("Nota guardada.")
                else: 
                    st.warning("El texto está vacío.")
                    
    with tab_audio:
        tipo_audio = st.selectbox("Clasificación preliminar:", ["URGENTE", "Anotación", "Enlace", "Música", "Tarea", "Entretenimiento"], key="tipo_audio")
        opcion_audio = st.radio("Entrada:", ["Micrófono", "Subir archivo"], horizontal=True)
        
        audio_a_procesar = None
        
        if opcion_audio == "Micrófono":
            if hasattr(st, "audio_input"):
                audio_a_procesar = st.audio_input("Grabar")
            else:
                st.warning("Actualiza Streamlit.")
        else:
            audio_a_procesar = st.file_uploader("Formato MP3/WAV", type=['mp3', 'wav', 'm4a'], label_visibility="collapsed")
        
        if audio_a_procesar is not None:
            if st.button("Transcribir y guardar", use_container_width=True):
                with st.spinner("Whisper escuchando..."):
                    try:
                        cliente_ia = Groq()
                        transcripcion = cliente_ia.audio.transcriptions.create(
                            file=("dictado.wav", audio_a_procesar.getvalue()),
                            model="whisper-large-v3",
                            response_format="json",
                            language="es"
                        )
                        texto_transcrito = transcripcion.text
                        if texto_transcrito:
                            guardar_nota(f"🎙️ {texto_transcrito}", tipo_audio)
                            st.success("Transcripción guardada.")
                        else:
                            st.warning("Voz no detectada.")
                    except Exception as e:
                        st.error(f"Error IA: {e}")

elif pantalla_segura == "buscador":
    st.button("⬅ Volver", on_click=cambiar_pantalla, args=("inicio",))
    st.header("🔍 Buscador")

    termino_busqueda = st.text_input("Palabra clave:", placeholder="Ej. receta, amazon, urgente...", label_visibility="collapsed")

    if termino_busqueda:
        conexion = conectar_db()
        cursor = conexion.cursor()
        
        # SQL estricto: Lo más nuevo arriba
        query = "SELECT id, contenido, tipo, fecha, estado FROM inbox WHERE (contenido LIKE ? OR tipo LIKE ?) AND estado='pendiente' ORDER BY id DESC"
        parametro_busqueda = f"%{termino_busqueda}%"
        cursor.execute(query, (parametro_busqueda, parametro_busqueda))
        resultados = cursor.fetchall()
        
        if resultados:
            st.markdown(f"<p style='color:#9DA5B4;'>{len(resultados)} resultados en bandeja.</p>", unsafe_allow_html=True)
            st.divider()
            
            for nota in resultados:
                id_nota, contenido, tipo, fecha, estado = nota
                with st.container():
                    st.markdown(f"**[{tipo}]** &nbsp;•&nbsp; <span style='color:#666; font-size: 0.8em;'>{fecha}</span>", unsafe_allow_html=True)
                    st.markdown(f"{contenido}")
                    st.markdown("<hr style='margin: 15px 0; border: none; border-top: 1px solid rgba(255,255,255,0.04);'>", unsafe_allow_html=True)
        else:
            st.info("No hay coincidencias.")
            
        conexion.close()

elif pantalla_segura == "procesado":
    st.button("⬅ Volver", on_click=cambiar_pantalla, args=("inicio",))
    st.header("✨ Procesamiento semántico") 
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    # SQL estricto: Procesamos lo más nuevo primero
    cursor.execute("SELECT id, contenido, tipo FROM inbox WHERE estado='pendiente' ORDER BY id DESC")
    entradas_pendientes = cursor.fetchall()

    if entradas_pendientes:
        if 'temas_detectados' not in st.session_state:
            if st.button("Iniciar escaneo de bandeja", use_container_width=True):
                with st.spinner('Construyendo mapa semántico con Llama 3...'):
                    
                    notas_urgentes = []
                    notas_musica = []
                    notas_normales = []
                    
                    for n in entradas_pendientes:
                        tipo_limpio = str(n[2]).strip().upper()
                        texto_limpio = str(n[1]).strip().upper()
                        
                        if tipo_limpio == "URGENTE" or "URGENTE" in texto_limpio:
                            notas_urgentes.append(n)
                        elif tipo_limpio == "MÚSICA" or tipo_limpio == "MUSICA":
                            notas_musica.append(n)
                        else:
                            notas_normales.append(n)
                            
                    temas_parseados = {}
                    
                    if len(notas_normales) > 0:
                        notas_formateadas = [f"ID: {nota[0]} | TEXTO: {nota[1]}" for nota in notas_normales]
                        texto = "\n".join(notas_formateadas)
                        total_normales = len(notas_normales)
                        
                        instrucciones_json = f"""
                        Eres un clasificador maestro estricto. Asigna una CATEGORÍA GENERAL a estas {total_normales} notas.
                        
                        REGLAS:
                        1. AGRUPA CONCEPTOS AMPLIOS: Evita micro-categorías.
                        2. FORMATO INVERSO (JSON): CLAVE=ID_Nota, VALOR=Categoría.
                        
                        Notas a analizar:
                        {texto}
                        """
                        try:
                            cliente_ia = Groq()
                            respuesta = cliente_ia.chat.completions.create(
                                messages=[{"role": "user", "content": instrucciones_json}],
                                model="llama-3.1-8b-instant",
                                response_format={"type": "json_object"},
                                temperature=0.0 
                            )
                            
                            contenido_ia = respuesta.choices[0].message.content
                            contenido_ia = contenido_ia.replace('```json', '').replace('```', '').strip()
                            diccionario_inverso = json.loads(contenido_ia)
                            
                            for nota_id_str, nombre_tema in diccionario_inverso.items():
                                try:
                                    nota_id = int(nota_id_str)
                                    if nombre_tema not in temas_parseados:
                                        temas_parseados[nombre_tema] = []
                                    temas_parseados[nombre_tema].append(nota_id)
                                except ValueError:
                                    pass
                            
                            ids_procesados = []
                            for ids in temas_parseados.values():
                                ids_procesados.extend(ids)
                                
                            ids_faltantes = [nota[0] for nota in notas_normales if nota[0] not in ids_procesados]
                            if ids_faltantes:
                                temas_parseados["Otros / Sin Clasificar"] = ids_faltantes
                                
                        except Exception as e:
                            st.error(f"Error de análisis: {e}")
                    
                    if len(notas_urgentes) > 0:
                        temas_parseados["URGENTE"] = [n[0] for n in notas_urgentes]
                    if len(notas_musica) > 0:
                        temas_parseados["Música"] = [n[0] for n in notas_musica]
                        
                    st.session_state['temas_detectados'] = temas_parseados
                    st.rerun() 
                    
        else:
            temas = st.session_state['temas_detectados']
            
            if st.button("🔄 Refrescar", key="btn_refrescar"):
                del st.session_state['temas_detectados']
                if 'tema_seleccionado' in st.session_state:
                    del st.session_state['tema_seleccionado']
                st.rerun()
                
            st.divider()

            temas_lista = list(temas.keys())
            temas_ordenados = []
            
            tema_urgente_encontrado = next((t for t in temas_lista if 'urgente' in t.lower()), None)
            tema_musica_encontrado = next((t for t in temas_lista if 'música' in t.lower() or 'musica' in t.lower()), None)
            
            if tema_urgente_encontrado:
                temas_ordenados.append(tema_urgente_encontrado)
                temas_lista.remove(tema_urgente_encontrado)
            if tema_musica_encontrado:
                temas_ordenados.append(tema_musica_encontrado)
                temas_lista.remove(tema_musica_encontrado)
            
            temas_ordenados.extend(temas_lista)

            if 'tema_seleccionado' not in st.session_state:
                st.markdown("### Selecciona un clúster:")
                patron_ancho = [0, 1, 2, 1] 
                
                for i, tema in enumerate(temas_ordenados):
                    cols_anchas = st.columns(3)
                    indice_columna = patron_ancho[i % len(patron_ancho)]
                    
                    with cols_anchas[indice_columna]:
                        icono = "⚫" if tema == tema_urgente_encontrado else "📄" if "Sin Clasificar" in tema else "📁"
                        tipo_boton = "primary" if tema == tema_urgente_encontrado else "secondary"
                        
                        if st.button(f"{icono} {tema}", type=tipo_boton, use_container_width=True, key=f"btn_tema_{i}"):
                            st.session_state['tema_seleccionado'] = tema

            else:
                col_izq, col_der = st.columns([1, 1.2], gap="large") 

                with col_izq:
                    st.markdown("### Clústeres:")
                    for i, tema in enumerate(temas_ordenados):
                        cols_burbujas = st.columns(2)
                        indice_columna = i % 2 
                        
                        with cols_burbujas[indice_columna]:
                            icono = "⚫" if tema == tema_urgente_encontrado else "📄" if "Sin Clasificar" in tema else "📁"
                            tipo_boton = "primary" if tema == tema_urgente_encontrado else "secondary"
                            
                            if st.button(f"{icono} {tema}", type=tipo_boton, use_container_width=True, key=f"btn_tema_lateral_{i}"):
                                st.session_state['tema_seleccionado'] = tema

                with col_der:
                    tema_elegido = st.session_state['tema_seleccionado']
                    st.markdown(f"**Revisando:** <span style='color:#F8F9FA;'>{tema_elegido}</span>", unsafe_allow_html=True)
                    
                    ids_tema = temas[tema_elegido]
                    notas_del_tema = [n for n in entradas_pendientes if n[0] in ids_tema]
                    
                    entradas_a_procesar = []
                    
                    # El contenedor de notas ahora tiene fondo integrado en CSS
                    with st.container(height=350):
                        for nota in notas_del_tema:
                            texto_completo = f"[{nota[2]}] {nota[1]}"
                            # Opt-in por defecto desmarcadas
                            if st.checkbox(texto_completo, value=False, key=f"chk_{nota[0]}"):
                                entradas_a_procesar.append(nota)
                    
                    st.divider()
                    
                    # El botón de compilar solo aparece si hay selección
                    if len(entradas_a_procesar) > 0:
                        if st.button(f"Compilar selección ({len(entradas_a_procesar)})", use_container_width=True):
                            resultado = f"# {tema_elegido}\n\n"
                            resultado += "\n".join([f"- {nota[1]}" for nota in entradas_a_procesar])
                            st.session_state['borrador_ia'] = resultado
                            st.session_state['ids_procesando'] = [nota[0] for nota in entradas_a_procesar]

                    if 'borrador_ia' in st.session_state:
                        st.subheader("Vista Previa")
                        contenido_final = st.text_area("", value=st.session_state['borrador_ia'], height=250, label_visibility="collapsed")
                        
                        nombre_limpio = tema_elegido.replace(' ', '_').replace('🧩_', '').replace('/', '_').replace('\\', '_')
                        titulo_archivo = st.text_input("Nombre del archivo .md:", value=nombre_limpio)
                        
                        if st.button("Confirmar y Guardar", type="primary", key="btn_guardar_final"):
                            directorio_base = os.path.dirname(os.path.abspath(__file__))
                            ruta_carpeta = os.path.join(directorio_base, "MiCerebro")
                            if not os.path.exists(ruta_carpeta): 
                                os.makedirs(ruta_carpeta)
                                
                            ruta_archivo = os.path.join(ruta_carpeta, f"{titulo_archivo}.md")
                            with open(ruta_archivo, "w", encoding="utf-8") as f:
                                f.write(contenido_final)
                            
                            fecha_procesado = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            
                            for id_nota in st.session_state['ids_procesando']:
                                cursor.execute("SELECT contenido, tipo FROM inbox WHERE id=?", (id_nota,))
                                datos_nota = cursor.fetchone()
                                
                                if datos_nota:
                                    cursor.execute('''
                                        INSERT INTO historial_procesados (id_nota_original, contenido, tipo, tema_asignado, fecha_procesado)
                                        VALUES (?, ?, ?, ?, ?)
                                    ''', (id_nota, datos_nota[0], datos_nota[1], tema_elegido, fecha_procesado))
                                
                                cursor.execute("UPDATE inbox SET estado='procesado' WHERE id=?", (id_nota,))
                                
                            conexion.commit()
                            
                            for k in ['temas_detectados','borrador_ia','ids_procesando', 'tema_seleccionado']:
                                if k in st.session_state: 
                                    del st.session_state[k]
                            
                            st.success("Guardado.")
                            st.rerun()
                            
    else: 
        st.info("Bandeja vacía.")
    conexion.close()

elif pantalla_segura == "archivo":
    st.button("⬅ Volver", on_click=cambiar_pantalla, args=("inicio",))
    st.header("🗄️ Historial")

    conexion = conectar_db()
    cursor = conexion.cursor()
    cursor.execute("SELECT id_historial, id_nota_original, contenido, tipo, tema_asignado, fecha_procesado FROM historial_procesados ORDER BY id_historial DESC")
    historial = cursor.fetchall()

    if historial:
        st.markdown(f"<p style='color:#9DA5B4;'>{len(historial)} registros.</p>", unsafe_allow_html=True)
        
        if st.button("Purgar registro", type="primary"):
            cursor.execute("DELETE FROM historial_procesados")
            conexion.commit()
            st.rerun()
            
        st.divider()
        
        for registro in historial:
            id_hist, id_orig, contenido, tipo, tema, fecha = registro
            # Expander integrado en el look oscuro
            with st.expander(f"{tema} | {fecha}"):
                st.markdown(f"{contenido}")
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("Restaurar", key=f"restaurar_{id_hist}"):
                        cursor.execute("UPDATE inbox SET estado='pendiente' WHERE id=?", (id_orig,))
                        cursor.execute("DELETE FROM historial_procesados WHERE id_historial=?", (id_hist,))
                        conexion.commit()
                        st.rerun()
                with col2:
                    if st.button("Eliminar", key=f"destruir_{id_hist}"):
                        cursor.execute("DELETE FROM historial_procesados WHERE id_historial=?", (id_hist,))
                        conexion.commit()
                        st.rerun()
    else:
        st.info("Registro vacío.")
        
    conexion.close()