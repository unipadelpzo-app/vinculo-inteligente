import streamlit as st

st.set_page_config(page_title="Vínculo Inteligente - Beta", page_icon="🤝")

st.title("🤝 Vínculo Inteligente")
st.subheader("Módulo de Mediación")
st.info("🤫 Secret Black Box: Nada de lo que digas será filtrado.")

# Selector de usuario
usuario = st.radio("Identifícate para iniciar la mediación:", ["Persona A", "Persona B"])

# Historial de chat
if "chat" not in st.session_state:
    st.session_state.chat = []

# Mostrar mensajes
for m in st.session_state.chat:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# Entrada de texto
if prompt := st.chat_input("Escribe aquí tu mensaje..."):
    st.session_state.chat.append({"role": usuario, "content": prompt})
    with st.chat_message(usuario):
        st.write(prompt)
    
    # Respuesta automática del Doctor IA (Simulada para esta prueba)
    respuesta_ia = f"Doctor IA: He recibido el mensaje de {usuario}. Analizando sin filtros... ✅"
    st.session_state.chat.append({"role": "assistant", "content": respuesta_ia})
    with st.chat_message("assistant"):
        st.write(respuesta_ia)
