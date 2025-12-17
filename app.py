import streamlit as st
import pandas as pd
import os

# --- 1. CONFIGURACIÓN INICIAL ---
st.set_page_config(
    page_title="Ludo System",
    page_icon="🟢",
    layout="centered" 
)

# --- 2. GESTIÓN DE NAVEGACIÓN (EL TRUCO) ---
# Si no existe una página guardada en la memoria, empezamos en 'ranking'
if 'page' not in st.session_state:
    st.session_state.page = 'ranking'

def ir_a_upload():
    st.session_state.page = 'upload'
    st.rerun()

def ir_a_ranking():
    st.session_state.page = 'ranking'
    st.rerun()

# --- 3. GESTIÓN DE DATOS ---
if not os.path.exists("victorias"):
    os.makedirs("victorias")

archivo_ranking = "ranking.csv"

def cargar_datos():
    if not os.path.exists(archivo_ranking):
        datos = {
            "Jugador": ["Tu Nombre", "Amigo 1", "Amigo 2"],
            "Victorias": [10, 5, 2],
            "Puntos": [1200, 850, 400]
        }
        pd.DataFrame(datos).to_csv(archivo_ranking, index=False)
    return pd.read_csv(archivo_ranking)

df = cargar_datos()

# --- 4. ESTILOS VISUALES (EL DISEÑO HERMOSO) ---
st.markdown("""
    <style>
    /* Importar fuente moderna y limpia */
    @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;600;700&display=swap');

    /* FONDO Y TEXTO BASE */
    .stApp {
        background-color: #050505;
        font-family: 'Rajdhani', sans-serif;
        color: #e0e0e0;
    }

    /* TÍTULOS */
    h1, h2, h3 {
        color: white;
        text-transform: uppercase;
        letter-spacing: 2px;
        text-align: center;
    }

    /* EL BOTÓN LLAMATIVO PRINCIPAL */
    .big-button {
        width: 100%;
        padding: 15px;
        background: linear-gradient(90deg, #00C853, #64DD17); /* Degradado Verde */
        color: black;
        font-size: 20px;
        font-weight: 800;
        text-align: center;
        border-radius: 12px;
        border: none;
        cursor: pointer;
        box-shadow: 0 0 15px rgba(100, 221, 23, 0.4);
        transition: transform 0.2s, box-shadow 0.2s;
        display: block;
        margin: 20px 0;
        text-decoration: none;
    }
    .big-button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 25px rgba(100, 221, 23, 0.7);
    }

    /* ESTILO DE LA TABLA */
    div[data-testid="stDataFrame"] {
        background-color: #111;
        border-radius: 10px;
        border: 1px solid #333;
        padding: 10px;
    }

    /* ESTILO TARJETAS */
    .card {
        background-color: #111;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #00C853;
        margin-bottom: 20px;
    }
    
    /* BOTONES NORMALES DE STREAMLIT */
    .stButton>button {
        border-radius: 8px;
        font-weight: bold;
        border: 1px solid #333;
        background-color: #1a1a1a;
        color: white;
    }
    .stButton>button:hover {
        border-color: #00C853;
        color: #00C853;
    }
    </style>
""", unsafe_allow_html=True)

# --- 5. PANTALLA 1: RANKING (HOME) ---
if st.session_state.page == 'ranking':
    
    # Encabezado
    st.title("SISTEMA LUDO")
    st.markdown("<p style='text-align: center; color: #888;'>CLASIFICACIÓN DE AGENTES ACTIVOS</p>", unsafe_allow_html=True)
    st.write("") # Espacio
    
    # Mostrar Tabla de Ranking
    df_show = df.sort_values(by="Puntos", ascending=False).reset_index(drop=True)
    df_show.index = df_show.index + 1
    
    # Decorar tabla
    rangos = []
    for i in range(len(df_show)):
        if i == 0: rangos.append("👑 MVP")
        elif i == 1: rangos.append("⭐ ELITE")
        elif i == 2: rangos.append("🟢 PRO")
        else: rangos.append("⚪ AGENTE")
    df_show.insert(0, "RANGO", rangos)

    st.dataframe(df_show, use_container_width=True, hide_index=True)

    st.write("---")
    
    # --- EL BOTÓN LLAMATIVO QUE PEDIJSTE ---
    # Usamos un botón de Streamlit pero con lógica de cambio de página
    st.markdown("### ¿Ganaste una partida?")
    if st.button("📸 SUBIR TU FOTO AQUÍ", use_container_width=True, type="primary"):
        ir_a_upload()


# --- 6. PANTALLA 2: SUBIR FOTO (UPLOAD) ---
elif st.session_state.page == 'upload':
    
    # Botón pequeño para volver
    if st.button("⬅ Volver al Ranking"):
        ir_a_ranking()
    
    st.title("EVIDENCIA DE MISIÓN")
    st.markdown("<div class='card'>Sube aquí la captura de pantalla de tu victoria para que sea validada en el sistema.</div>", unsafe_allow_html=True)
    
    # Área de carga
    archivo = st.file_uploader("Seleccionar archivo de imagen", type=["jpg", "png", "jpeg"])
    
    if archivo:
        st.image(archivo, caption="Previsualización", use_column_width=True)
        st.write("")
        
        # Botón de guardar (Verde brillante)
        if st.button("CONFIRMAR Y GUARDAR EN SISTEMA", use_container_width=True):
            ruta = os.path.join("victorias", archivo.name)
            with open(ruta, "wb") as f:
                f.write(archivo.getbuffer())
            
            st.success("¡Imagen guardada correctamente!")
            st.balloons()
            
            # Opción para volver automático después de guardar
            st.write("---")
            if st.button("Volver al inicio"):
                ir_a_ranking()