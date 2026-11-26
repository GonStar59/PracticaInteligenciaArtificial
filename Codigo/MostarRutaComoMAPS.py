
import streamlit as st

def mostar(ruta,colores_lineas):
 #Codigo ostra ruta como google maps idea se pued ir mejorando pero es mucho lio por ahora lo dejo asi lo podeis ir cambiando
    if(ruta != None):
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

                    
                    punto , nombreLinea, hora =st.columns([0.1,6,2])

                    with nombreLinea:
                        st.write(f"__{origen}__ L{linea}")
                    with hora:
                        st.write(f"__{horaSalida}__")

                    barra, paradas = st.columns([0.5,10])

                    with paradas:
                        with st.expander(str(camino["tiempo"])+" min "+str(len(camino["lista"]))+" paradas",type="compact"):
                            for p in camino["lista"][1:-1]:
                                st.write(f":small[{p.nombre}]")


                    punto2 , nombreLinea2, hora2 =st.columns([0.1,6,2])

                    with nombreLinea2:
                        st.write(f"__{origen}__ L{linea}")
                    with hora2:
                        st.write(f"__{horaSalida}__")

                    st.markdown(f"""
                        <style>
                            .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) {{
                                background-color: {color};
                                border-radius: 4px;
                            }}
                        </style>
                        """, unsafe_allow_html=True
                    )
            elif (camino["tipo"] == "transbordo" or camino["tipo"] == "andar"):
                with st.container(border=False,key=f"tramo_{i}"):
                    barra, paradas = st.columns([0.5,10])
                    with paradas:
                        st.write("Ande "+str(camino["tiempo"])+" min ")
                
                    st.markdown(f"""
                        <style>
                            .st-key-tramo_{i} [data-testid="stColumn"]:nth-child(1) {{
                                background-color: gray;
                                border-radius: 4px;
                            }}
                        </style>
                        """, unsafe_allow_html=True
                    )