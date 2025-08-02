# 🤖 Projeto Oráculo

**Um chatbot inteligente com múltiplos provedores de IA, desenvolvido com Streamlit e LangChain**

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-v1.38.0-red.svg)
![LangChain](https://img.shields.io/badge/langchain-v0.3.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📋 Sobre o Projeto

O **Oráculo** é uma aplicação de chat inteligente que permite conversar com diferentes modelos de IA de forma unificada. Com uma interface moderna e intuitiva, o projeto suporta múltiplos provedores de IA e mantém o histórico de conversações.

## ✨ Funcionalidades

- 🤖 **Múltiplos Provedores de IA**: Suporte para Groq e OpenAI
- 💬 **Chat em Tempo Real**: Interface de conversação com streaming de respostas
- 🧠 **Memória de Conversação**: Histórico persistente entre mensagens
- 📁 **Upload de Arquivos**: Suporte planejado para PDFs, CSVs, TXT, sites e vídeos do YouTube
- 🔑 **Gerenciamento de API Keys**: Persistência segura das chaves de acesso
- 🎨 **Interface Moderna**: UI limpa e responsiva com Streamlit

## 🚀 Modelos Suportados

### Groq
- `gemma2-9b-it`
- `llama-3.1-8b-instant`
- `llama-3.1-70b-versatile`

### OpenAI
- `gpt-4o`
- `gpt-4o-mini`
- `gpt-3.5-turbo`

## 🛠️ Tecnologias Utilizadas

- **[Streamlit](https://streamlit.io/)** - Framework para interface web
- **[LangChain](https://python.langchain.com/)** - Framework para aplicações com LLM
- **[Groq](https://groq.com/)** - Provedor de IA de alta performance
- **[OpenAI](https://openai.com/)** - Modelos GPT avançados
- **Python 3.8+** - Linguagem de programação

## 📦 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. **Clone o repositório**
```bash
git clone https://github.com/hytalofernando/projeto-oraculo.git
cd projeto-oraculo
```

2. **Crie um ambiente virtual**
```bash
python -m venv .venv
```

3. **Ative o ambiente virtual**

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

4. **Instale as dependências**
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Como Executar

1. **Ative o ambiente virtual** (se não estiver ativo)
2. **Execute a aplicação**
```bash
streamlit run app.py
```

3. **Acesse no navegador**
- URL Local: `http://localhost:8501`
- A aplicação abrirá automaticamente no seu navegador padrão

## 🎯 Como Usar

### 1. Configuração Inicial
1. Na sidebar, vá para a aba **"Seleções de Modelos"**
2. Escolha o **provedor de IA** (Groq ou OpenAI)
3. Selecione o **modelo desejado**
4. Insira sua **API key** do provedor escolhido
5. Clique em **"Inicializar Oráculo"**

### 2. Conversando
1. Digite sua mensagem no campo de chat
2. Pressione Enter ou clique no botão de envio
3. Aguarde a resposta streaming do modelo
4. Continue a conversa - o histórico será mantido

### 3. Upload de Arquivos (Em Desenvolvimento)
- A aba **"Upload de arquivos"** permite selecionar diferentes tipos de conteúdo
- Funcionalidade completa será implementada em versões futuras

## 📁 Estrutura do Projeto

```
projeto-oraculo/
├── app.py              # Aplicação principal Streamlit
├── requirements.txt    # Dependências do projeto
├── .gitignore         # Arquivos ignorados pelo Git
├── .venv/             # Ambiente virtual (não versionado)
└── README.md          # Documentação do projeto
```

## 🔑 Configuração de API Keys

### Groq API Key
1. Acesse [console.groq.com](https://console.groq.com)
2. Crie uma conta ou faça login
3. Gere uma nova API key
4. Cole no campo correspondente na aplicação

### OpenAI API Key
1. Acesse [platform.openai.com](https://platform.openai.com)
2. Crie uma conta ou faça login
3. Vá para "API Keys" no dashboard
4. Gere uma nova API key
5. Cole no campo correspondente na aplicação

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📝 Roadmap

- [ ] Implementar upload e processamento de PDFs
- [ ] Adicionar suporte a vídeos do YouTube
- [ ] Processamento de websites e CSVs
- [ ] Sistema de templates de prompts
- [ ] Exportação de conversas
- [ ] Modo escuro/claro
- [ ] Configurações avançadas de modelo

## ⚠️ Limitações Conhecidas

- Upload de arquivos ainda não implementado
- Sem persistência de conversas entre sessões
- API keys armazenadas apenas na sessão atual

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

**Fernando Hytalo**
- GitHub: [@hytalofernando](https://github.com/hytalofernando)
- LinkedIn: [Fernando Hytalo](https://www.linkedin.com/in/fernando-hytalo/)

## 🙏 Agradecimentos

- [Streamlit](https://streamlit.io/) pela fantástica framework
- [LangChain](https://python.langchain.com/) pelo ecosystem robusto
- [Groq](https://groq.com/) pela API de alta performance
- [OpenAI](https://openai.com/) pelos modelos avançados

---

⭐ **Se este projeto foi útil para você, considere dar uma estrela!**