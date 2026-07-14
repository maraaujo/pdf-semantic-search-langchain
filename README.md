# pdf-semantic-search-langchain

Projeto de busca semântica em documentos PDF utilizando Python, LangChain, PostgreSQL com pgVector, Docker e OpenAI.

O sistema realiza a ingestão de um arquivo PDF, divide o conteúdo em partes menores, gera embeddings, armazena os vetores no PostgreSQL com pgVector e permite que o usuário faça perguntas sobre o conteúdo do documento pelo terminal.

As respostas são geradas com base apenas nas informações recuperadas do PDF.

---

## Tecnologias utilizadas

- Python
- LangChain
- PostgreSQL
- pgVector
- Docker
- OpenAI

---

## Estrutura do projeto

```txt
pdf-semantic-search-langchain/
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── document.pdf
├── src/
│   ├── ingest.py
│   ├── search.py
│   └── chat.py
└── README.md
```

---

## Como rodar

### 1. Criar e ativar o ambiente virtual

No Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

No Linux ou macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 2. Instalar as dependências

```powershell
pip install -r requirements.txt
```

---

### 3. Configurar o arquivo `.env`

Crie um arquivo chamado `.env` na raiz do projeto com base no arquivo `.env.example`.

Exemplo:

```env
OPENAI_API_KEY=sua_chave_openai_aqui
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/vectordb
```

O arquivo `.env` não deve ser enviado para o GitHub, pois contém informações sensíveis.

---

### 4. Subir o PostgreSQL com Docker

Com o Docker Desktop aberto, execute:

```powershell
docker compose up -d
```

Para verificar se o container está rodando:

```powershell
docker ps
```

---

### 5. Rodar a ingestão do PDF

O arquivo `document.pdf` deve estar na raiz do projeto.

Depois execute:

```powershell
python src/ingest.py
```

Esse comando lê o PDF, divide o conteúdo em partes menores, gera os embeddings e salva os vetores no PostgreSQL com pgVector.

---

### 6. Rodar o chat

Depois da ingestão, execute:

```powershell
python src/chat.py
```

O terminal ficará aguardando perguntas sobre o conteúdo do PDF.

Para encerrar o chat, digite:

```txt
sair
```

---

## Fluxo de funcionamento

O funcionamento do projeto segue este fluxo:

1. O arquivo `document.pdf` é carregado.
2. O texto do PDF é dividido em chunks.
3. Cada chunk é transformado em embedding.
4. Os embeddings são salvos no PostgreSQL com pgVector.
5. O usuário faz uma pergunta pelo terminal.
6. A aplicação busca os trechos mais relevantes do PDF.
7. A LLM recebe os trechos recuperados como contexto.
8. A resposta é gerada com base apenas no conteúdo do PDF.

---

## Principais arquivos

### `src/ingest.py`

Responsável por fazer a ingestão do PDF.

Esse script lê o arquivo `document.pdf`, divide o conteúdo em chunks, gera embeddings e salva os vetores no PostgreSQL.

### `src/search.py`

Responsável pela busca semântica.

Esse script conecta ao banco vetorial e retorna os trechos mais relevantes de acordo com a pergunta do usuário.

### `src/chat.py`

Responsável pela interação via terminal.

Esse script recebe a pergunta do usuário, busca os trechos relevantes no banco vetorial e envia o contexto para a LLM gerar uma resposta.

---

## Observação sobre segurança

O arquivo `.env` contém dados sensíveis, como a chave da OpenAI, e não deve ser commitado no GitHub.

O projeto utiliza o arquivo `.env.example` apenas como modelo de configuração.

Exemplo de `.gitignore`:

```gitignore
venv/
.env
__pycache__/
.pytest_cache/
*.pyc
```

---

## Status do projeto

Projeto desenvolvido como atividade prática de ingestão, armazenamento vetorial e busca semântica em documentos PDF utilizando LangChain, PostgreSQL, pgVector, Docker e OpenAI.
