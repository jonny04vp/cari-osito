import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Para ti ❤️", page_icon="🧸", layout="centered")

# Título de la app
st.title("Tengo una pregunta muy importante... 🫣")
st.subheader("¿Me amas?")

# Creamos dos columnas para poner los botones uno al lado del otro
col1, col2 = st.columns(2)

with col1:
    boton_si = st.button("Sí 🥰", use_container_width=True)

with col2:
    boton_no = st.button("No 😠", use_container_width=True)

# URL de un GIF de Tiernosito (Tenderheart Bear)
# Si prefieres usar una imagen tuya, cambia esto por "osito.png" y guarda la imagen en la misma carpeta.
url_osito = "https://media.tenor.com/5v4u1K42kfkAAAAi/care-bears-tenderheart-bear.gif"

# Lógica de los botones
if boton_si:
    st.balloons()  # ¡Efecto de globos volando!
    st.image(url_osito, width=350)
    st.markdown("## ¡Te amo mashh! ❤️🧸✨")

elif boton_no:
    st.image(url_osito, width=350)
    st.markdown("## ¡Ygual te amoo! 🤭❤️🧸")