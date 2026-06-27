import streamlit as st

st.set_page_config(page_title="Bot de Herrajes", page_icon="🤖", layout="centered")

# Estilo para simular un historial de chat estable
st.markdown("""
    <style>
    .reportview-container .main .block-container{ max-width: 600px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 Asistente Virtual Textual")
st.write("Escribí el número de opción en la barra de chat de abajo y presioná Enter.")
st.write("---")

# Inicializar variables de estado si no existen
if "pantalla" not in st.session_state:
    st.session_state.pantalla = "principal"
if "historial" not in st.session_state:
    st.session_state.historial = []

# Función para agregar mensajes al "chat" visual
def mostrar_chat():
    for tipo, texto in st.session_state.historial:
        if tipo == "bot":
            st.markdown(f"🤖 **BOT:** {texto}")
        else:
            st.markdown(f"👤 **Vos:** {texto}")

# Contenedor para renderizar el menú actual en pantalla
menu_placeholder = st.container()

with menu_placeholder:
    if st.session_state.pantalla == "principal":
        st.markdown("""
        ========================================================
        ¡Hola! Bienvenido al asistente virtual de la empresa.
        Por favor, seleccioná el número del sector por el que consultás:
        **1.** Herrajes Batientes
        **2.** Herrajes Corredizos
        **3.** Repuestos
        **4.** Obras Industriales (Puertas seccionales, rampas, cortinas rápidas)
        **5.** Otra consulta / Ninguna de las anteriores
        ========================================================
        """)

    elif st.session_state.pantalla == "batientes":
        st.markdown("""
        --------------------------------------------------------
        Seleccionaste **[1] Herrajes Batientes**.
        Para indicarte el modelo correcto, ¿la puerta es entrante o superpuesta?
        **1.** Es una puerta SUPERPUESTA
        **2.** Es una puerta ENTRANTE
        **3.** No sé qué significa / Necesito ayuda
        **4.** ⬅️ Volver al menú principal
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "batientes_superpuestos":
        st.markdown("""
        --------------------------------------------------------
        Seleccionaste **Herrajes Batientes Superpuestos**.
        Por favor, elegí la categoría según el peso estimado de la puerta:
        **1.** LIVIANOS (Hasta 80 kg)
        **2.** PESADOS (Hasta 120 kg)
        **3.** ⬅️ Volver al menú anterior
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "superpuestos_livianos":
        st.markdown("""
        --------------------------------------------------------
        Modelos disponibles para **Puertas Superpuestas Livianas (Hasta 80 kg)**:
        Seleccioná el cierre que estás buscando:
        **1.** Cierre F 200
        **2.** Cierre 1220
        **3.** Cierre 6220
        **4.** Modelo MH 1221
        **5.** ⬅️ Volver al menú anterior
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "superpuestos_pesados":
        st.markdown("""
        --------------------------------------------------------
        Modelos disponibles para **Puertas Superpuestas Pesadas (Hasta 120 kg)**:
        Seleccioná el cierre que estás buscando:
        **1.** Cierre 1216
        **2.** Cierre 1316
        **3.** ⬅️ Volver al menú anterior
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "corredizos":
        st.markdown("""
        --------------------------------------------------------
        Seleccionaste **[2] Herrajes Corredizos**.
        Seleccioná el rango de peso aproximado de la hoja de tu puerta:
        **1.** Hasta 40 kg (Sistema Modelo 1040)
        **2.** Hasta 80 kg (Sistema Modelo 2320)
        **3.** Hasta 120 kg (Sistema Modelo 1640)
        **4.** ⬅️ Volver al menú principal
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "menu_ancho_1040":
        st.markdown("""
        --------------------------------------------------------
        El sistema **Modelo 1040** es para puertas de hasta 1400 mm de ancho.
        Por favor, seleccioná el ancho específico de tu hoja:
        **1.** Hasta 1000 mm de ancho
        **2.** Hasta 1200 mm de ancho
        **3.** Hasta 1400 mm de ancho
        **4.** ⬅️ Volver al menú principal
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "menu_ancho_2320":
        st.markdown("""
        --------------------------------------------------------
        El sistema **Modelo 2320** es para hojas desde 900 mm hasta 2300 mm de ancho.
        Seleccioná el ancho específico de tu hoja:
        **1.** Hasta 900 mm de ancho | **2.** Hasta 1100 mm de ancho
        **3.** Hasta 1300 mm de ancho | **4.** Hasta 1500 mm de ancho
        **5.** Hasta 1700 mm de ancho | **6.** Hasta 1900 mm de ancho
        **7.** Hasta 2100 mm de ancho | **8.** Hasta 2300 mm de ancho
        **9.** ⬅️ Volver al menú principal
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "menu_ancho_1640":
        st.markdown("""
        --------------------------------------------------------
        El sistema **Modelo 1640** es para hojas de hasta 120 kg y anchos de 900 mm a 2900 mm.
        Seleccioná el rango de ancho específico de tu hoja:
        **1.** De 900 mm a 1300 mm de ancho
        **2.** De 1300 mm a 1700 mm de ancho
        **3.** De 1700 mm a 2100 mm de ancho
        **4.** De 2100 mm a 2500 mm de ancho
        **5.** De 2500 mm a 2900 mm de ancho
        **6.** ⬅️ Volver al menú principal
        --------------------------------------------------------
        """)

    elif st.session_state.pantalla == "repuestos":
        st.markdown("""
        --------------------------------------------------------
        Seleccionaste **[3] Repuestos**.
        ¿De qué tipo de producto es el repuesto que necesitás?
        **1.** Repuestos para Herrajes Batientes
        **2.** Repuestos para Herrajes Corredizos
        **3.** Repuestos de otra índole (Puertas industriales, rampas, etc.)
        **4.** ⬅️ Volver al menú principal
        --------------------------------------------------------
        """)

# Mostrar el histórico de respuestas abajo del menú para que no se pierda la info
mostrar_chat()

# Entrada de texto estilo WhatsApp abajo de todo
entrada = st.chat_input("Tu opción aquí...")

if entrada:
    opcion = entrada.strip()
    st.session_state.historial.append(("usuario", opcion))
    
    # --- LOGICA DE PROCESAMIENTO (TU CODIGO PYTHON ORIGINAL) ---
    if st.session_state.pantalla == "principal":
        if opcion == "1":
            st.session_state.pantalla = "batientes"
        elif opcion == "2":
            st.session_state.pantalla = "corredizos"
        elif opcion == "3":
            st.session_state.pantalla = "repuestos"
        elif opcion == "4":
            st.session_state.historial.append(("bot", "Te estamos derivando al Área de Obras Industriales.\n\n🔗 Hacé clic acá para chatear por WhatsApp: [WS OBRAS]"))
        elif opcion == "5":
            st.session_state.historial.append(("bot", "Entendido. Te derivamos con el sector general de Obras para ayudarte.\n\n🔗 Hacé clic acá para chatear por WhatsApp: [WS OBRAS]"))
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida. Intentemos de nuevo."))
        st.rerun()

    elif st.session_state.pantalla == "batientes":
        if opcion == "1":
            st.session_state.pantalla = "batientes_superpuestos"
        elif opcion == "2":
            st.session_state.historial.append(("bot", "Información de modelos para Puertas Entrantes:\n\n- 📦 **Modelo 216**: Diseñado para puertas de hasta 100 kg.\n\n🔗 Contactate con el Área de Herrajes: [WS HERRAJES]"))
        elif opcion == "3":
            st.session_state.historial.append(("bot", "¡No te preocupes! Podés descargar este instructivo explicativo en PDF: [Enlace_Explicativo_Herrajes.pdf]"))
        elif opcion == "4":
            st.session_state.pantalla = "principal"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "batientes_superpuestos":
        if opcion == "1":
            st.session_state.pantalla = "superpuestos_livianos"
        elif opcion == "2":
            st.session_state.pantalla = "superpuestos_pesados"
        elif opcion == "3":
            st.session_state.pantalla = "batientes"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "superpuestos_livianos":
        if opcion == "1":
            st.session_state.historial.append(("bot", "**Cierre F 200**:\n- Cierre automático de 1 punto.\n- No precisa bloques adicionales.\n- Manija de plástico / Cuerpo de aluminio.\n💰 **Precio:** USD 100\n🔗 Contactar: [WS HERRAJES]"))
        elif opcion == "2":
            st.session_state.historial.append(("bot", "**Cierre 1220**:\n- Peso máx: 80 Kg / Espesor mín: 45 mm.\n- 1 manija ext. y 1 int. con topes.\n- 2 bloques de cierre.\n💰 **Precio:** USD 150\n🔗 Contactar: [WS HERRAJES]"))
        elif opcion == "3":
            st.session_state.historial.append(("bot", "**Cierre 6220**:\n- Peso máx: 80 Kg / Espesor mín: 45 mm.\n- ⚠️ **Manija exterior DESPLAZADA**.\n- 2 bloques de cierre.\n💰 **Precio:** USD 150\n🔗 Contactar: [WS HERRAJES]"))
        elif opcion == "4":
            st.session_state.historial.append(("bot", "**Modelo MH 1221**:\n- Cierre automático de composite.\n- Un punto de cierre exterior superpuesta.\n- Bisagras de Composite con rampa.\n💰 **Precio:** USD 234\n🔗 Contactar: [WS HERRAJES]"))
        elif opcion == "5":
            st.session_state.pantalla = "batientes_superpuestos"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "superpuestos_pesados":
        if opcion == "1":
            st.session_state.historial.append(("bot", "**Cierre 1216**:\n- Peso máx: 120 Kg / Espesor mín: 100 mm.\n- 1 manija ext. y 1 int. con topes.\n- 2 bloques de cierre.\n💰 **Precio:** USD 210\n🔗 Contactar: [WS HERRAJES]"))
        elif opcion == "2":
            st.session_state.historial.append(("bot", "**Cierre 1316**:\n- Peso máx: 150 Kg / Espesor mín: 100 mm.\n💰 **Precio:** Consultar cotización actual.\n🔗 Contactar: [WS HERRAJES]"))
        elif opcion == "3":
            st.session_state.pantalla = "batientes_superpuestos"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "corredizos":
        if opcion == "1":
            st.session_state.pantalla = "menu_ancho_1040"
        elif opcion == "2":
            st.session_state.pantalla = "menu_ancho_2320"
        elif opcion == "3":
            st.session_state.pantalla = "menu_ancho_1640"
        elif opcion == "4":
            st.session_state.pantalla = "principal"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "menu_ancho_1040":
        precios = {"1": ("Modelo 1011", "USD 1.000"), "2": ("Modelo 1012", "USD 1.150"), "3": ("Modelo 1013", "USD 1.340")}
        if opcion in precios:
            mod, pr = precios[opcion]
            st.session_state.historial.append(("bot", f"Para hojas seleccionadas corresponde el **{mod}**. 💰 **Precio:** {pr}\n🔗 Contactate: [WS HERRAJES]"))
        elif opcion == "4":
            st.session_state.pantalla = "principal"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "menu_ancho_2320":
        precios = {
            "1": ("Modelo 2321", "USD 1.500"), "2": ("Modelo 2322", "USD 1.700"), "3": ("Modelo 2323", "USD 1.400"),
            "4": ("Modelo 2324", "USD 1.600"), "5": ("Modelo 2325", "USD 1.750"), "6": ("Modelo 2326", "USD 1.980"),
            "7": ("Modelo 2327-A", "USD 2.000"), "8": ("Modelo 2327", "USD 2.370")
        }
        if opcion in precios:
            mod, pr = precios[opcion]
            st.session_state.historial.append(("bot", f"Corresponde el **{mod}**. 💰 **Precio:** {pr}\n🔗 Contactate: [WS HERRAJES]"))
        elif opcion == "9":
            st.session_state.pantalla = "principal"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "menu_ancho_1640":
        precios = {
            "1": ("Modelo 1641", "USD 2.500"), "2": ("Modelo 1642", "USD 2.650"),
            "3": ("Modelo 1643", "USD 2.740"), "4": ("Modelo 1644", "USD 2.890"),
            "5": ("Modelo 1645", "USD 3.000")
        }
        if opcion in precios:
            mod, pr = precios[opcion]
            st.session_state.historial.append(("bot", f"Corresponde el **{mod}**. 💰 **Precio:** {pr}\n🔗 Contactate: [WS HERRAJES]"))
        elif opcion == "6":
            st.session_state.pantalla = "principal"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()

    elif st.session_state.pantalla == "repuestos":
        if opcion in ["1", "2"]:
            st.session_state.historial.append(("bot", "Perfecto. Las consultas de repuestos de herrajes las maneja el Área de Herrajes.\n🔗 [WS HERRAJES]"))
        elif opcion == "3":
            st.session_state.historial.append(("bot", "Entendido. Para componentes industriales, te derivamos al Área de Postventa y Reparaciones.\n🔗 [WS POSTVENTA]"))
        elif opcion == "4":
            st.session_state.pantalla = "principal"
        else:
            st.session_state.historial.append(("bot", "❌ Opción no válida."))
        st.rerun()
