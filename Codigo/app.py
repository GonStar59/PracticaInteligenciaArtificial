import zoneinfo

import streamlit as st
import Datos
import Constantes
import unicodedata
from datetime import datetime, time ,date
from zoneinfo import ZoneInfo
import folium
from streamlit_folium import st_folium
from CalcularRuta import calcular_ruta
from MostarRutaMaps import mostar

#Informacion de pestaña
st.set_page_config(page_title="Metro Monterrey", page_icon=":subway:", layout="wide")
#Streamlit vuelve a ejecutar el script en cada interaccion pero Constantes se mantiene en memoria,
# asi que solo cargamos los datos la primera vez (si no, ESTACIONES y GRAFO acaban con objetos distintos)
if not Constantes.ESTACIONES:
    Datos.obtenerRuta()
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
def nodo_estacion(id_estacion):
    #Como al poner el id nos da todos los elementos estacion como lineas de metro haya en esa estacion cogemos 
    # la primera que nos sale pues todas tienen el mismo nombre.
   return next(iter(Constantes.ESTACIONES[id_estacion].values()))

def estacion_mas_cercana(latitud, longitud):
    id_sol = None
    dif=float('inf')
    for id_estacion in Constantes.ESTACIONES:
        estacion=nodo_estacion(id_estacion)
        difaux=(estacion.latitud - latitud)**2 +(estacion.longitud - longitud)**2
        if difaux<dif:
            id_sol=id_estacion
            dif=difaux
    if dif>0.004**2:
        return None
    return id_sol

def nombre_estacion(id_estacion):
    #Como al poner el id nos da todos los elementos estacion como lineas de metro haya en esa estacion cogemos 
    # la primera que nos sale pues todas tienen el mismo nombre.
    if id_estacion==None:
        return "-Selecciona una estación-"
    else:
        return nodo_estacion(id_estacion).nombre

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

def aplicar_clic(id_estacion):
    if st.session_state.origen is None:
        st.session_state.origen= id_estacion
    elif st.session_state.destino is None and st.session_state.origen != id_estacion:
        st.session_state.destino=id_estacion
    else:
        st.session_state.origen=id_estacion
        st.session_state.destino=None


#colores de lineas de metro
colores_lineas = {
    1: "#FFFF00",  # Amarillo
    2: "#00FF00",  # Verde
    3: "#FF0000",  # Rojo  
}

if st.session_state.pendiente is not None:
    aplicar_clic(st.session_state.pendiente)
    st.session_state.pendiente=None
    

with st.sidebar:
    st.title("Selecciona tu ruta" )
    st.caption("También puedes seleccionar las estaciones en el mapa")
    st.selectbox("Estación de origen", lista_Estaciones, key="origen", format_func=nombre_estacion)
    st.selectbox("Estación de destino", lista_Estaciones, key="destino", format_func=nombre_estacion)
    a, b = st.columns(2)
    a.button("Intercambiar", on_click=intercambiar_estaciones)
    b.button("Limpiar", on_click=limpiar_seleccion)
    st.subheader("Opciones de viaje")
    LlegarantesActivado = st.toggle("Llegar antes de: ",key="llegar_antes",value=False)

if LlegarantesActivado:
    etiqHora = "Hora de llegada"
    etiqDia = "Dia de llegada"
else:
    etiqHora = "Hora de salida"
    etiqDia = "Dia de salida"

with st.sidebar:  
    hora_salida = st.time_input(etiqHora, key="hora_salida", value=None, step=60)
    st.date_input(etiqDia,key="dia_salida", value=datetime.now(ZoneInfo("America/Monterrey")).date(),format="DD/MM/YYYY")
    st.toggle("Adaptada a movilidad reducida", value=False, key="accesibilidad_cliente")
    st.toggle("Evitar trasbordos", value=False, key="evitar_trasbordos")

#si no se ha puesto hora se pone la actual de Monterrey
if hora_salida is None:
    hora = datetime.now(zoneinfo.ZoneInfo("America/Monterrey"))
    minutos_salida = hora.hour*60+hora.minute
else: 
    minutos_salida=hora_salida.hour*60+hora_salida.minute
    
opciones_de_viaje = {
    "accesibilidad_cliente": st.session_state.accesibilidad_cliente,
    "hora_salida": minutos_salida,
    "dia_salida":st.session_state.dia_salida,
    "evitar_trasbordos": st.session_state.evitar_trasbordos,
    "llegar_antes": st.session_state.llegar_antes
}

#Calculo de la ruta cuando hay origen y destino
ruta = None
if st.session_state.origen is not None and st.session_state.destino is not None:
    ruta = calcular_ruta(st.session_state.origen, st.session_state.destino, opciones_de_viaje)

#Creacion del mapa
def crear_mapa(id_origen, id_destino, ruta):
    # Crear un mapa centrado en Monterrey
    mapa = folium.Map(location=[25.6866, -100.3161], zoom_start=12, tiles='Esri.WorldGrayCanvas')

    for salida, llegada in Constantes.GRAFO.edges():
        if salida.id == llegada.id:
            continue  #Es un trasbordo, no se dibuja
        folium.PolyLine(
            locations=[(salida.latitud, salida.longitud), (llegada.latitud, llegada.longitud)],
            color=colores_lineas[salida.linea],
            weight=6,
            opacity=0.9,
            tooltip=f"{salida.nombre} ({salida.linea}) → {llegada.nombre} ({llegada.linea})"
        ).add_to(mapa)
    for id_estacion in Constantes.ESTACIONES.keys():
        estacion = nodo_estacion(id_estacion)
        if id_estacion == id_origen:
            color = 'green'
            radius = 10
        elif id_estacion == id_destino:
            color = 'red'
            radius = 10
        else:
            color = 'black'
            radius = 5
        text = estacion.nombre
        if estacion.accesible:
            text += "♿"
        folium.CircleMarker(
            location=(estacion.latitud, estacion.longitud),
            radius=radius,
            color=color,
            weight=2,
            fill=True,
            fill_color=color,
            fill_opacity=1,
            tooltip=text
        ).add_to(mapa)
    return mapa

c1, c2 = st.columns([3,2])
with c1:
    salida_mapa=st_folium(crear_mapa(st.session_state.origen, st.session_state.destino, ruta), width=700, height=600, returned_objects=["last_object_clicked"], key="mapa")
if salida_mapa is not None:
    clic=salida_mapa.get("last_object_clicked")
    if clic is not None and clic != st.session_state.ultimo_click:
        st.session_state.ultimo_click=clic
        id_estacion=estacion_mas_cercana(clic["lat"] , clic["lng"])
        if id_estacion is not None:
            st.session_state.pendiente=id_estacion
            st.rerun()

with c2:
    st.subheader("Ruta a tomar")
    if(ruta == None):
        st.info("Selecciona una estación de origen y una estación de destino para calcular su ruta.")
    else:
        mostar(ruta,colores_lineas)