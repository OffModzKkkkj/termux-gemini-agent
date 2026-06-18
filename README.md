# termux-gemini-agent

Este repositório contém um agente de IA desenvolvido para funcionar no Termux, utilizando a API do Google Gemini. Ele permite que você interaja com os modelos de linguagem do Gemini diretamente do seu celular, transformando seu dispositivo móvel em uma poderosa ferramenta de IA.

## Funcionalidades

- **Interação com a API Gemini**: Envie prompts e receba respostas dos modelos de linguagem do Google Gemini.
- **Execução via Termux**: Otimizado para rodar em ambientes Termux no Android.
- **Agente de IA**: Exemplo de como construir um agente simples para automatizar tarefas ou responder a perguntas.

## Pré-requisitos

Para utilizar este projeto, você precisará de:

- Um smartphone Android com o aplicativo [Termux](https://termux.com/) instalado.
- Conexão à internet.
- Uma chave de API do Google Gemini. Você pode obtê-la em [Google AI Studio](https://ai.google.dev/).

## Instalação e Configuração

Siga os passos abaixo para configurar e executar o agente Gemini no seu Termux:

### 1. Instalar Termux

Se você ainda não tem o Termux instalado, baixe-o da [Google Play Store](https://play.google.com/store/apps/details?id=com.termux) ou [F-Droid](https://f-droid.org/packages/com.termux/).

### 2. Configurar Termux

Abra o Termux e execute os seguintes comandos para atualizar os pacotes e instalar o Python:

```bash
pkg update && pkg upgrade -y
pkg install python -y
pkg install git -y
```

### 3. Clonar o Repositório

Clone este repositório para o seu Termux:

```bash
git clone https://github.com/SEU_USUARIO/termux-gemini-agent.git
cd termux-gemini-agent
```

### 4. Instalar Dependências Python

Instale as bibliotecas Python necessárias:

```bash
pip install google-generativeai
```

### 5. Configurar Chave de API

Crie um arquivo `.env` na raiz do projeto (`termux-gemini-agent/`) e adicione sua chave de API do Gemini:

```
GEMINI_API_KEY='SUA_CHAVE_DE_API_AQUI'
```

**ATENÇÃO**: Nunca compartilhe sua chave de API publicamente. Mantenha-a segura.

### 6. Executar o Agente

Crie um arquivo `gemini_agent.py` (ou similar) com o código do seu agente. Um exemplo básico seria:

```python
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('GEMINI_API_KEY')
if not API_KEY:
    raise ValueError("GEMINI_API_KEY não encontrada no arquivo .env")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel('gemini-pro')

def chat_with_gemini(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erro ao se comunicar com a API Gemini: {e}"

if __name__ == "__main__":
    print("Agente Gemini iniciado. Digite 'sair' para encerrar.")
    while True:
        user_input = input("Você: ")
        if user_input.lower() == 'sair':
            break
        
        response = chat_with_gemini(user_input)
        print(f"Gemini: {response}")
```

Para executar o agente, use o comando:

```bash
python gemini_agent.py
```

## Uso

Após iniciar o `gemini_agent.py`, você poderá digitar suas perguntas ou comandos e o agente Gemini responderá. Experimente diferentes prompts para ver as capacidades do modelo.

## Contribuição

Sinta-se à vontade para contribuir com este projeto, abrindo issues ou pull requests.

## Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
