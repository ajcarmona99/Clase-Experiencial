import streamlit as st
from database import run_query, get_tables

st.set_page_config(page_title="Residencia", layout="centered")
st.title("Gestor Web de Residencias")

st.write("Ejecuta consultas SQL:")
consulta = st.text_area("Escribe tu consulta SQL", "SELECT * FROM estudiantes;", height=200)

if st.button("Ejecutar"):
    try:
        df = run_query(consulta)
        st.success("Consulta ejecutada correctamente")
        st.dataframe(df)

    except Exception as e:
        st.error(str(e))

with st.expander("Tablas disponibles"):
    for t in get_tables():
        st.write("-", t)

