
import streamlit as st

# Título de la aplicación
st.title("Calculadora Básica")

# Entradas para los números
st.write("---")
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Ingresa el primer número", value=0.0, format="%.2f")

with col2:
    num2 = st.number_input("Ingresa el segundo número", value=0.0, format="%.2f")

# Selección de la operación
st.write("---")
operacion = st.selectbox(
    "Elige una operación",
    ("Suma", "Resta", "Multiplicación", "División")
)

# Botón para calcular
st.write("---")
if st.button("Calcular"):
    resultado = 0.0
    error = False

    if operacion == "Suma":
        resultado = num1 + num2
    elif operacion == "Resta":
        resultado = num1 - num2
    elif operacion == "Multiplicación":
        resultado = num1 * num2
    elif operacion == "División":
        if num2 != 0:
            resultado = num1 / num2
        else:
            st.error("Error: No se puede dividir por cero.")
            error = True

    if not error:
        st.success(f"El resultado de la {operacion.lower()} es: **{resultado:.2f}**")
