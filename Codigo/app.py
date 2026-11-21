import streamlit as st
import Datos
import Constantes

st.set_page_config(page_title="Metro Monterrey", page_icon=":subway:", layout="wide")
Datos.obtenerRuta();
st.title("Metro Monterrey")
st.write(Constantes.ESTACIONES)
st.write("Bienvenido a la aplicación de rutas del Metro de Monterrey. Esta aplicación te permite encontrar la ruta más rápida entre dos estaciones del metro, teniendo en cuenta la accesibilidad y la velocidad máxima del tren.")