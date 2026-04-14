import streamlit as st

st.title("⚽ IA Apuestas Liga MX")

st.write("Bienvenido a tu IA de apuestas 🚀")

# --------------------------
# INPUTS
# --------------------------
local = st.text_input("Equipo Local")
visitante = st.text_input("Equipo Visitante")

momio_local = st.number_input("Momio Local")
momio_empate = st.number_input("Momio Empate")
momio_visitante = st.number_input("Momio Visitante")

goles_local = st.number_input("Goles promedio local")
goles_visitante = st.number_input("Goles promedio visitante")

# --------------------------
# BOTÓN
# --------------------------
if st.button("Predecir"):
    st.subheader("🔮 Resultado")

    st.write("Local:", local)
    st.write("Visitante:", visitante)

    if goles_local > goles_visitante:
        st.success("👉 Probable: GANA LOCAL")
    elif goles_visitante > goles_local:
        st.success("👉 Probable: GANA VISITANTE")
    else:
        st.info("👉 Probable: EMPATE")
