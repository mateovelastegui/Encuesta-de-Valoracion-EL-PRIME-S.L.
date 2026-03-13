import streamlit as st

# 1. Configuración de la interfaz
st.set_page_config(page_title="Encuesta EL PRIME S.A.", page_icon="👟", layout="centered")

# 2. Estilo Minimalista (Blanco y Negro como marca de calzado)
st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    h1, h3 { color: #000000 !important; font-family: 'Helvetica', sans-serif; }
    .stButton>button { 
        background-color: #000000; 
        color: white; 
        border-radius: 2px; 
        border: none;
        width: 100%;
    }
    .stButton>button:hover { background-color: #333333; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("👟 EL PRIME S.A.")
st.subheader("Tu opinión como minorista nos importa")

# 3. Cuerpo de la Encuesta
with st.container():
    st.write("---") # Línea divisoria minimalista
    
    val_proceso = st.select_slider(
        "¿Qué tan fácil fue realizar tu pedido?",
        options=["Difícil", "Regular", "Fácil", "Muy Fácil", "Excelente"]
    )
    
    val_producto = st.radio(
        "Calidad del calzado (Línea deportiva/casual):",
        ["Excelente", "Buena", "Aceptable", "No es lo que esperaba"]
    )
    
    logistica = st.selectbox(
        "¿El tiempo de entrega fue el correcto?",
        ["Sí, a tiempo", "Con retraso", "Antes de lo esperado"]
    )

    comentarios = st.text_area("¿En qué podemos mejorar para tu próximo lote?")

    if st.button("ENVIAR VALORACIÓN"):
        if comentarios:
            st.success("¡Gracias! Datos enviados a la central de EL PRIME S.A.")
            st.balloons()
        else:
            st.warning("Por favor, rellena los campos antes de enviar.")
            