import streamlit as st
from PIL import Image

st.set_page_config(page_title="EhecatlDx", page_icon="🫁")

st.title("🫁 EhecatlDx")
st.subheader("Sistema de análisis de imágenes pulmonares")

st.divider()

imagen = st.file_uploader(
    "Sube una radiografía de tórax", 
    type=["png", "jpg", "jpeg"]
)

if imagen:
    st.image(imagen, caption="Imagen cargada correctamente")
    st.success("✅ Imagen recibida, lista para análisis")