import zoneinfo
import math
import streamlit as st
import Datos
import Constantes
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo
import folium
from streamlit_folium import st_folium
from CalcularRuta import calcular_ruta
from MostarRutaMaps import mostar

#Informacion de pestaña
st.set_page_config(page_title="Metro Monterrey", page_icon=Constantes.ICON, layout="wide")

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
colores_lineas = Constantes.colores_lineas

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
    falta_hora=LlegarantesActivado and hora_salida is None
    if falta_hora:
        st.warning("Elige hora de llegada o desactiva la función")
    st.date_input(etiqDia,key="dia_salida", value=datetime.now(zoneinfo.ZoneInfo("America/Monterrey")).date(),format="DD/MM/YYYY")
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
misma_estacion=False
sin_ruta=False
if st.session_state.origen is not None and st.session_state.destino is not None and not falta_hora:
    if(st.session_state.origen == st.session_state.destino):
        misma_estacion=True
    else:
        ruta = calcular_ruta(st.session_state.origen, st.session_state.destino, opciones_de_viaje)
        if ruta is None:
            sin_ruta=True

#Creacion del mapa
def crear_mapa_base():
    # Crear un mapa centrado en Monterrey
    mapa = folium.Map(location=[25.6866, -100.3161], zoom_start=12, tiles='Esri.WorldGrayCanvas')

    folium.map.CustomPane("estaciones", z_index=450).add_to(mapa)
    folium.map.CustomPane("marcadores", z_index=500).add_to(mapa)
    
    
    for id_estacion in Constantes.ESTACIONES.keys():
        estacion = nodo_estacion(id_estacion)
        text = estacion.nombre
        if estacion.accesible:
            text += "♿"
        
        else:
            color = 'black'
            radius = 5
        folium.CircleMarker(
            location=(estacion.latitud, estacion.longitud),
            radius=radius,
            color=color,
            weight=2,
            fill=True,
            fill_color=color,
            fill_opacity=1,
            tooltip=text,
            pane="estaciones"
        ).add_to(mapa)
    
    
    return mapa


def mostar_mapa(id_origen, id_destino, ruta):
    # Crear un mapa centrado en Monterrey
    fg = folium.FeatureGroup(name="RUTA")
    for salida, llegada in Constantes.GRAFO.edges():
        grosor = 6
        if ruta is not None:
            grosor = 6
        if salida.id == llegada.id:
            continue  #Es un trasbordo, no se dibuja
        folium.PolyLine(
            locations=[(salida.latitud, salida.longitud), (llegada.latitud, llegada.longitud)],
            color=colores_lineas[salida.linea],
            weight=grosor,
            opacity=0.7,
            tooltip=f"{salida.nombre} ({salida.linea}) → {llegada.nombre} ({llegada.linea})"
        ).add_to(fg)



    
    if ruta is not None:
        camino = ruta["camino"]
        if(len(camino)>1):
            for salida, llegada in zip(camino[0:-1],camino[1:]):
                if salida.id == llegada.id:
                    continue  #Es un trasbordo, no se dibuja
                folium.PolyLine(
                    locations=[(salida.latitud, salida.longitud), (llegada.latitud, llegada.longitud)],
                    color="black",
                    weight=10,
                    opacity=1,
                    tooltip=f"{salida.nombre} ({salida.linea}) → {llegada.nombre} ({llegada.linea})"
                ).add_to(fg)
                folium.PolyLine(
                    locations=[(salida.latitud, salida.longitud), (llegada.latitud, llegada.longitud)],
                    color="gray",
                    weight=8,
                    opacity=1,
                    tooltip=f"{salida.nombre} ({salida.linea}) → {llegada.nombre} ({llegada.linea})"
                ).add_to(fg)
                folium.PolyLine(
                    locations=[(salida.latitud, salida.longitud), (llegada.latitud, llegada.longitud)],
                    color=colores_lineas[salida.linea],
                    weight=7,
                    opacity=1,
                    tooltip=f"{salida.nombre} ({salida.linea}) → {llegada.nombre} ({llegada.linea})"
                ).add_to(fg)

        #como no se ve vien en el mapa cuando tienes que andar vamos a hacer una curva como maps que te lo muestre con puntitos que son los puntos normales de siempre de las esatciones pero grises y mas pequeños
        #para ello hay que parametrizar la curva entre ambos puntos un poco lio que debe estar centrada en la mitad de ambas rectas  ooooo si lo multiplico por sus cordenadas da bien el calculo a ver probemos
        origen = next(iter(Constantes.ESTACIONES[id_origen].values()))
        destino = next(iter(Constantes.ESTACIONES[id_destino].values()))


        cordsOr=[origen.latitud,origen.longitud]
        cordsDes=[destino.latitud,destino.longitud]
        #calcuylamos el centro del circulo
        centro = [(cordsOr[0]+cordsDes[0])/2,(cordsOr[1]+cordsDes[1])/2]
        #calculamos el radio del circulo
        radio = math.sqrt((cordsOr[0]-centro[0])**2+(cordsOr[1]-centro[1])**2)

        anguloI = math.atan2(cordsOr[1] - centro[1], cordsOr[0] - centro[0])
        coefdeAplastamiento=0.5
        for theta in range(1,31,3):
            theta = -theta / 10
            
            #idea aplicar un giro antes para que nuestro puntos esten solo en las cordenadas x pra achatar las cordenadas y y luego aplicar el giro invero el angulo de giro es nuetro angulo inicial
            sinGiro=[(radio*math.cos(theta)),(radio*coefdeAplastamiento*math.sin(theta))]
            #girarlo y desplazamiento a nueto centro
            nuevaLat= centro[0] + (sinGiro[0]*math.cos(anguloI)-sinGiro[1]*math.sin(anguloI))
            nuevaLong= centro[1] + (sinGiro[0]*math.sin(anguloI)+sinGiro[1]*math.cos(anguloI))
            folium.CircleMarker(
                location=(nuevaLat,nuevaLong),
                radius=2,
                color="blue",
                weight=2,
                fill=True,
                fill_color="blue",
                fill_opacity=1,
            ).add_to(fg)


       

    for id_estacion in Constantes.ESTACIONES.keys():
        estacion = nodo_estacion(id_estacion)
        text = estacion.nombre
        if estacion.accesible:
            text += "♿"
        if id_estacion == id_origen:
            folium.Marker(
                location=(estacion.latitud, estacion.longitud),
                icon=folium.DivIcon(
                    html='<i class="fa fa-location-crosshairs" style="font-size:20px; color:#4285FF;"></i>',
                    icon_size=(20, 20),
                    icon_anchor=(10,10),
                    ),
                tooltip=text,
                pane= "marcadores"
            ).add_to(fg)
            color = 'white'
            radius = 5
            folium.CircleMarker(
                location=(estacion.latitud, estacion.longitud),
                radius=radius,
                color=color,
                weight=2,
                fill=True,
                fill_color=color,
                fill_opacity=1,
                tooltip=text,
                pane= "estaciones"
            ).add_to(fg)

        elif id_estacion == id_destino:
            folium.Marker(
                location=(estacion.latitud, estacion.longitud),
                icon=folium.DivIcon(
                    html='<i class="fa fa-location-dot" style="font-size:24px; color:red;"></i>',
                    icon_size=(24, 24),
                    icon_anchor=(9,24),
                    ),
                tooltip=text,
                pane= "marcadores"
            ).add_to(fg)
            color = 'white'
            radius = 5
            folium.CircleMarker(
                location=(estacion.latitud, estacion.longitud),
                radius=radius,
                color=color,
                weight=2,
                fill=True,
                fill_color=color,
                fill_opacity=1,
                tooltip=text,
                pane= "estaciones"
            ).add_to(fg)
        
        
    return fg

c1, c2 = st.columns([3,2])
with c1:

    salida_mapa=st_folium(crear_mapa_base(),
        width=700,
        height=600,
        returned_objects=["last_object_clicked"],
        key="mapa",
        feature_group_to_add=mostar_mapa(st.session_state.origen, st.session_state.destino, ruta)
        )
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
    if falta_hora:
        st.warning("Para 'Llegar antes de' selecciona una hora de llegada",icon=":material/alarm_off:")
    elif misma_estacion:
        st.warning("Origen y salida son la misma estación")
    elif sin_ruta:
        st.warning("No hay ruta posible con estas opciones",icon=":material/conversion_path_off:")
    elif(ruta is None):
        st.info("Selecciona una estación de origen y una estación de destino para calcular su ruta.")
    else:
        mostar(ruta,colores_lineas)

with st.sidebar:
    st.divider()
    st.markdown("Web icon by: ")
    st.markdown('<a href="https://commons.wikimedia.org/wiki/File:Metrorrey_logo_2007_relanzado_oficialmente.png">Andrés DM27</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons',unsafe_allow_html=True)