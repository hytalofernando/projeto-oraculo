import streamlit as st
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq


TIPOS_DE_ARQUIVOS = [
    'Site', 'Youtube', 'Pdf', 'Csv', 'Txt'
]

PROVEDORES_DE_IA = {'Groq': 
                        {'modelos': ['gemma2-9b-it','llama-3.1-8b-instant','llama-3.1-70b-versatile'], 'chat': ChatGroq},
                    'OpenAI': 
                        {'modelos': ['gpt-4o','gpt-4o-mini','gpt-3.5-turbo'], 'chat': ChatOpenAI}}

MEMORIA = ConversationBufferMemory()

def carrega_modelo(provedor, modelo, api_key):
    chat = PROVEDORES_DE_IA[provedor]['chat'](model=modelo, api_key=api_key)
    st.session_state['chat'] = chat




def pagina_chat():
    st.header("🤖 Bem-vindo ao Oráculo", divider=True)
    chat_model = st.session_state.get('chat')
    memoria = st.session_state.get("memoria", MEMORIA)

    for mensagem in memoria.buffer_as_messages:
        chat = st.chat_message(mensagem.type)
        chat.markdown(mensagem.content)
    
    input_usuario = st.chat_input("Fale com oráculo")

    if input_usuario:

        chat = st.chat_message('human')
        chat.markdown(input_usuario)

        chat = st.chat_message('ai')
        resposta = chat.write_stream(chat_model.stream(input_usuario))

        memoria.chat_memory.add_user_message(input_usuario)
        memoria.chat_memory.add_ai_message(resposta)
        st.session_state.memoria = memoria

def sidebar():
    st.sidebar.title("🧠 Escolha a opção")
    tabs = st.tabs(['Upload de arquivos', 'Seleções de Modelos'])
    with tabs[0]:
       tipo_arquivo = st.selectbox("Selecione o tipo de arquivo", TIPOS_DE_ARQUIVOS)
       if tipo_arquivo == 'Site':
           arquivo = st.text_input("Digite a URL do site")
       elif tipo_arquivo == 'Youtube':
           arquivo = st.text_input("Digite a URL do video")
       elif tipo_arquivo == 'Pdf':
           arquivo = st.file_uploader("Selecione o arquivo PDF", type="pdf")
       elif tipo_arquivo == 'Csv':
           arquivo = st.file_uploader("Selecione o arquivo CSV", type="csv")
       elif tipo_arquivo == 'Txt':
           arquivo = st.file_uploader("Selecione o arquivo TXT", type="txt")


    with tabs[1]:
        provedor = st.selectbox("Selecione o provedor de IA", PROVEDORES_DE_IA.keys())
        modelos = st.selectbox("Selecione o modelo de IA", PROVEDORES_DE_IA[provedor]['modelos'])
        api_key = st.text_input(f"Digite a API key do provedor de IA {provedor}",
                                value=st.session_state.get(f'api_key_{provedor}', ''))

        st.session_state[f'api_key_{provedor}'] = api_key


    if st.button("Inicializar Oráculo", use_container_width=True):
        carrega_modelo(provedor, modelos, api_key)



    

    
       
def main():
    pagina_chat()
    with st.sidebar:
        sidebar()

if __name__ == "__main__":
    main()
