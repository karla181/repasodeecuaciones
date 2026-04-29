import streamlit as st
import random

st.set_page_config(
    page_title="Ecuaciones de Primer Grado",
    page_icon="❄️",
    layout="centered"
)

st.title("📘 Repaso: Ecuaciones de Primer Grado")
st.write("Resuelve la ecuación. La respuesta siempre será un número del **1 al 10**.")

if "ejercicio" not in st.session_state:
    x = random.randint(1, 10)
    a = random.randint(1, 10)
    b = random.randint(1, 20)
    c = a * x + b

    st.session_state.ejercicio = {
        "x": x,
        "a": a,
        "b": b,
        "c": c
    }

def nuevo_ejercicio():
    x = random.randint(1, 10)
    a = random.randint(1, 10)
    b = random.randint(1, 20)
    c = a * x + b

    st.session_state.ejercicio = {
        "x": x,
        "a": a,
        "b": b,
        "c": c
    }

ejercicio = st.session_state.ejercicio

st.subheader("✏️ Resuelve:")
st.latex(f"{ejercicio['a']}x + {ejercicio['b']} = {ejercicio['c']}")

respuesta = st.number_input(
    "Ingresa el valor de x:",
    min_value=1,
    max_value=10,
    step=1
)

if st.button("✅ Verificar respuesta"):
    if respuesta == ejercicio["x"]:
        st.success("¡Correcto! 🎉❄️")
        st.snow()
    else:
        st.error("Incorrecto. Inténtalo de nuevo 💪")

if st.button("🔄 Nuevo ejercicio"):
    nuevo_ejercicio()
    st.rerun()
