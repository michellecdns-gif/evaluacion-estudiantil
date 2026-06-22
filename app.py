import streamlit as st

# Configuración de la página web
st.set_page_config(page_title="Evaluación Estudiantil", page_icon="🎓", layout="centered")

# Título y diseño en la web
st.title("🎓 Sistema de Evaluación Estudiantil")
st.write("Ingresá tus notas a continuación para verificar tu estatus académico.")
st.markdown("---")

# Creamos tres columnas en la web para que los inputs queden uno al lado del otro
col1, col2, col3 = st.columns(3)

with col1:
    nota1 = st.number_input("Asignatura 1:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
with col2:
    nota2 = st.number_input("Asignatura 2:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
with col3:
    nota3 = st.number_input("Asignatura 3:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)

st.markdown("---")

# Botón para activar el cálculo
if st.button("Calcular Estatus Académico", type="primary"):
    
    # Lista de notas obtenidas de la web
    notas = [nota1, nota2, nota3]
    
    # Tus funciones lógicas adaptadas
    promedio = sum(notas) / len(notas)
    
    # Mostrar el promedio en una tarjeta visual linda
    st.metric(label="Tu Promedio General", value=f"{promedio:.2f}")
    
    # Determinar situación
    if promedio >= 6.0:
        st.success(f"🎉 **Estatus: Aprobado**. ¡Felicitaciones!")
    else:
        st.error(f"❌ **Estatus: Reprobado**. Necesitás reforzar las materias.")
        