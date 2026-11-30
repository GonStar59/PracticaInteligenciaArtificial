
import streamlit as st

def mostar(ruta,colores_lineas):# no va a funcionar igual pero funcionara
 #Codigo ostra ruta como google maps idea se pued ir mejorando pero es mucho lio por ahora lo dejo asi lo podeis ir cambiando
     if(ruta != None):

            with st.container(border=False,key="resumen"):
                try:
                    st.divider(gap="xxsmall") #el gap solo funciona en streamlit-nigthly todavia no esta saldra en la version 1.68 
                except:
                    st.divider()
                tiempo = ""
                tiempoh = ruta['costeConCambios']//60
                minutosRes = ruta['costeConCambios']%60
                if tiempoh != 0:
                    tiempo  = tiempo  +str(tiempoh)+" h"
                    if minutosRes != 0:
                        tiempo = tiempo +" y "

                if minutosRes != 0:
                    tiempo = tiempo +str(minutosRes)+" min"

                

                st.markdown(f"#### {tiempo} ",unsafe_allow_html=True,anchors=False)
                st.markdown(f'{ruta["hora_salida"].strftime("%H:%M")}-{ruta["hora_llegada"].strftime("%H:%M")}')
                st.markdown(f'{ruta["resumen"]}')

                if ruta["avisos"] is not None:
                    with st.container(key="avisos"):
                        for aviso in ruta["avisos"]:
                            st.warning(f"{aviso}",icon=":material/warning:",)
                            


                try:
                    st.divider(gap="xxsmall") #el gap solo funciona en streamlit-nigthly todavia no esta saldra en la version 1.68 
                except:
                    st.divider()
                

            listaInfo = ruta["listaInfo"]
            i = 0
            for camino in listaInfo:
                i = i + 1
                
                if(camino["tipo"] == "tren"):
                    origen = camino["lista"][0].nombre
                    destino = camino["lista"][-1].nombre
                    horaSalida = camino["horaSalida"].strftime("%H:%M")
                    horaLlegada = camino["horaLlegada"].strftime("%H:%M")
                    linea = camino["linea"]
                    color = colores_lineas[linea]
        
                    with st.container(border=False,key=f"tramo_{i}"):
        
                        barra, paradas = st.columns([0.5,10])
                        with paradas:
                            st.write(f"__{origen}__ ")
                            with st.container(horizontal=True, horizontal_alignment="distribute"):
                                st.markdown(f':color[ &nbsp;&nbsp; __L{linea}__ &nbsp;&nbsp; ]{{foreground="black" background="{color}"}}&nbsp; :gray[:small[{camino["ruta"]}]]    ')
                                st.markdown(f"#### __{horaSalida}__", width="content",unsafe_allow_html=True,anchors=False)
                            
                            with st.expander(str(len(camino["lista"]))+" paradas ("+str(camino["tiempo"])+" min) ",type="compact",key=f"exp_{i}",on_change="rerun"):
                                
                                for p in camino["lista"][1:-1]:
                                    st.write(f"&emsp;:gray[:small[{p.nombre}]]", unsafe_allow_html=True)

                            try:
                                st.divider(gap="xxsmall") #el gap solo funciona en streamlit-nigthly todavia no esta saldra en la version 1.68 
                            except:
                                st.divider()

                            with st.container(horizontal=True, horizontal_alignment="distribute"):
                                st.markdown(f"__{destino}__", width="content")
                                st.markdown(f":gray[__{horaLlegada}__]", width="content")
    
                        with barra:
                            st.markdown(":color[:material/subway:]{foreground='black' background='white'}&nbsp;&nbsp;")
    
                        
        
                        st.markdown(f"""
                            <style>
                                .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1),
                                .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) * {{
                                    overflow: visible !important;
                                }}
                                .st-key-tramo_{i} [data-testid="stHorizontalBlock"] {{
                                    flex-wrap: nowrap !important;
                                }}
                                .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) {{
                                    background-color: {color};
                                    border-radius: 4px;
                                    flex: 0 0 10px !important;
                                    min-width: 10px !important;
                                    max-width: 10px !important;
                                }}
                                .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) p {{
                                    display: flex;
                                    justify-content: center;
                                    margin: 0;
                                }}
                                .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) p > span {{
                                    border-radius: 65% !important;
                                    width: 20px !important;
                                    min-width: 20px !important;
                                    max-width: 20px !important;
                                    height: 20px !important;
                                    flex-shrink: 0 !important;
                                    padding: 0 !important;
                                    display: inline-flex !important;
                                    align-items: center;
                                    justify-content: center;
                                    
                                }}
                                .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) p span {{
                                    font-size: 16px !important;
                                    margin-bottom: 1px;
                                    margin-right: 1px;
                                }}
                            </style>
                            """, unsafe_allow_html=True
                        )
                elif (camino["tipo"] == "transbordo"):
    
                    if(camino["tiempo"]>0):
                        with st.container(border=False,key=f"tramo_{i}"):
                            with st.expander("", type="step"):
                                pass
                            with st.expander("Ande "+str(camino["tiempo"])+" min ",icon=":material/subway_walk:", type="step"):
                                pass
                            with st.expander("", type="step"):
                                pass
                            
                    else:
                        with st.expander("", type="step"):
                            pass
                        with st.expander("Mantengase en el tren y espere a que vuelva a salir",icon=":material/subway:", type="step"):
                            pass
                        with st.expander("", type="step"):
                            pass
                elif (camino["tipo"] == "andar"):
                
                    
                    with st.container(border=False,key=f"tramo_{i}"):
    
                       
                        with st.expander("", type="step"):
                            pass
                        with st.expander("Ande "+str(camino["tiempo"])+" min ",icon=":material/directions_walk:", type="step"):
                            pass
                        with st.expander("", type="step"):
                            pass
                       
                        
            
        
    
       
    
            