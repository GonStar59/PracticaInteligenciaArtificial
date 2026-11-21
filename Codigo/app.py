import streamlit as st
import Datos
import Constantes
import unicodedata

#Informacion de pestaña
st.set_page_config(page_title="Metro Monterrey", page_icon=":subway:", layout="wide")
Datos.obtenerRuta();
st.title("Metro Monterrey")
st.write("Bienvenido a la aplicación de rutas del Metro de Monterrey. " \
"Esta aplicación te permite encontrar la ruta más rápida entre dos estaciones del metro," \
" teniendo en cuenta la accesibilidad y la velocidad máxima del tren.")
#Vaiables de sesion
if 'origen' not in st.session_state:
    st.session_state.origen = None
if 'destino' not in st.session_state:
    st.session_state.destino = None
if 'ultimo_click' not in st.session_state:
    st.session_state.ultimo_click = None   
if 'pendiente' not in st.session_state:
    st.session_state.pendiente = None

#Lista de estaciones
#Eliminamos tildes a las estaciones
def eliminar_tildes(nombre):
    return unicodedata.normalize('NFD', nombre).encode('ascii', 'ignore').decode('utf-8').lower()

#Sacamos el nombre de la estacion con su id
def nombre_estacion(id_estacion):
    #Como al poner el id nos da todos los elementos estacion como lineas de metro haya en esa estacion cogemos 
    # la primera que nos sale pues todas tienen el mismo nombre.
    if id_estacion==None:
        return "-Selecciona una estación-"
    else:
        return next(iter(Constantes.ESTACIONES[id_estacion].values())).nombre

def nombre_estacion_sin_tildes(id_estacion):
    return eliminar_tildes(nombre_estacion(id_estacion))

#Creamos una lista con las estaciones ordenadas por nombre
estaciones_ordenadas = sorted(Constantes.ESTACIONES.keys(), key=nombre_estacion_sin_tildes)

lista_Estaciones=[None] + estaciones_ordenadas

def intercambiar_estaciones():
    st.session_state.origen, st.session_state.destino = st.session_state.destino, st.session_state.origen

def limpiar_seleccion():
    st.session_state.origen = None
    st.session_state.destino = None

with st.sidebar:
    st.title("Selecciona tu ruta" )
    st.selectbox("Estación de origen", lista_Estaciones, key="origen", format_func=nombre_estacion)
    st.selectbox("Estación de destino", lista_Estaciones, key="destino", format_func=nombre_estacion)
    a, b = st.columns(2)
    a.button("Intercambiar", on_click=intercambiar_estaciones)
    b.button("Limpiar", on_click=limpiar_seleccion)
    st.caption("También puedes seleccionar las estaciones en el mapa")


