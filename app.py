

import streamlit as st
import requests


API_KEY = "app-1KAws2s5RYFw0UBmyk669WCE"
URL = "https://api.dify.ai/v1/chat-messages"

st.set_page_config(
    page_title="Ajudante de estudos",
    page_icon="🎓",
    layout="centered"
)


# interface com o CSS


st.markdown("""
<style>

/* Fundo geral */
.stApp {
    background: linear-gradient(135deg, #dbeafe, #eff6ff);
}

/* Título */
.titulo {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #1e3a8a;
    margin-bottom: 5px;
}

/* Subtítulo */
.subtitulo {
    text-align: center;
    color: #475569;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Caixa principal */
.caixa {
    background: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.08);
}

/* Resposta */
.resposta {
    background: #f1f5f9;
    padding: 18px;
    border-radius: 15px;
    margin-top: 20px;
    border-left: 5px solid #2563eb;
}

/* Botão */
.stButton>button {
    width: 100%;
    background-color: #2563eb;
    color: white;
    border-radius: 12px;
    height: 45px;
    font-size: 16px;
    border: none;
}

.stButton>button:hover {
    background-color: #1d4ed8;
}

</style>
""", unsafe_allow_html=True)


# Titulo 

st.markdown('<div class="titulo">🎓 Ajudante Virtual</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitulo">Tenha respostas sobre qualquer matéria escolar</div>', unsafe_allow_html=True)


#Configuração do Dify
def perguntar_ia(pergunta):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "inputs": {},
        "query": pergunta,
        "response_mode": "blocking",
        "user": "usuário"
    }

    resposta = requests.post(URL, headers=headers, json=data)
    return resposta.json()["answer"]


st.markdown('<div class="caixa">', unsafe_allow_html=True)

pergunta = st.text_input("Como posso te ajudar?:")

if st.button("Perguntar"):
    if pergunta != "":
        resposta = perguntar_ia(pergunta)

        st.markdown(
            f'<div class="resposta"><b> Resposta:</b><br><br>{resposta}</div>',
            unsafe_allow_html=True
        )
    else:
        st.warning("Por favor digite algo primeiro.")

st.markdown('</div>', unsafe_allow_html=True)
