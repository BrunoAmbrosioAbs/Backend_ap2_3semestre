🎓 Sistema de Gestão Acadêmica — Backend (Django + Django REST Framework)

Backend desenvolvido com Django e Django REST Framework, responsável por gerenciar alunos, disciplinas e notas.
Também é responsável pelos relatórios personalizados de alunos e professores, integrando-se com o frontend em Streamlit.

📋 Descrição:

Este projeto implementa um sistema acadêmico completo, permitindo o controle de alunos, disciplinas e notas.
Além disso, oferece relatórios detalhados, tanto por aluno quanto por disciplina, permitindo que professores acompanhem o desempenho geral das turmas.

⚙️ Funcionalidades:

1️⃣ Cadastro e consulta de alunos
2️⃣ Cadastro e consulta de disciplinas
3️⃣ Registro e listagem de notas
4️⃣ Relatório individual do aluno
5️⃣ Relatório do professor (com lista de alunos e média da disciplina)
6️⃣ Retorno dos dados em formato JSON
7️⃣ Integração total com o frontend em Streamlit

🧱 Estrutura do Projeto:

O projeto é dividido em duas partes principais: o diretório core, que contém as configurações do Django, e o app cadastro_aluno, onde ficam os modelos, rotas e APIs.

backend/
│
├── cadastro_aluno/
│ ├── api.py -> Endpoints e lógicas da API
│ ├── models.py -> Modelos de dados (Aluno, Disciplina, Nota)
│ ├── serializers.py -> Serializadores do Django REST Framework
│ ├── urls.py -> Rotas específicas do app
│ └── views.py
│
├── core/
│ ├── settings.py -> Configurações do Django
│ ├── urls.py -> Roteamento global
│ └── wsgi.py / asgi.py -> Configurações WSGI/ASGI
│
├── db.sqlite3 -> Banco de dados padrão
└── manage.py -> Gerenciador de comandos do Django

🧩 Modelos Principais:

O sistema trabalha com três entidades principais: Aluno, Disciplina e Nota.

👨‍🎓 Aluno: nome, matrícula e e-mail
📖 Disciplina: nome, semestre e carga horária
🧮 Nota: conecta alunos e disciplinas, registrando a nota obtida

🚀 Endpoints da API:

/api/v1/cadastro_aluno/consultar-alunos/ — Lista todos os alunos cadastrados
/api/v1/cadastro_aluno/consultar-disciplinas/ — Lista todas as disciplinas
/api/v1/cadastro_aluno/cadastrar-aluno/ — Cadastra um novo aluno
/api/v1/cadastro_aluno/cadastrar-disciplina/ — Cadastra uma nova disciplina
/api/v1/cadastro_aluno/relatorio-aluno/<id_aluno>/ — Retorna o relatório individual de um aluno
/api/v1/cadastro_aluno/relatorio-disciplina/<id_disciplina>/ — Retorna todos os alunos e suas notas em uma disciplina, além da média geral da turma

📊 Exemplo de Resposta (Relatório do Professor):

GET /api/v1/cadastro_aluno/relatorio-disciplina/1/

Resposta:
{
"disciplina": {
"nome": "Matemática Aplicada",
"semestre": "2025.1",
"carga": 60
},
"media_geral": 7.8,
"alunos": [
{ "nome": "João Silva", "nota": 8.0 },
{ "nome": "Maria Souza", "nota": 7.5 }
]
}

⚡ Como Executar o Projeto:

1 - Clonar o Repositório
git clone https://github.com/BrunoAmbrosioAbs/Backend_ap2_3semestre

cd sistema-academico-backend

2 - Criar e Ativar o Ambiente Virtual (opcional, mas recomendado)
python -m venv venv
Ativar:
Windows: venv\Scripts\activate
Linux/Mac: source venv/bin/activate

3 - Instalar Dependências com Poetry
poetry install

4 - Aplicar Migrações do Banco de Dados
python manage.py makemigrations
python manage.py migrate

5 - Rodar o Servidor

Com Django (modo clássico):
python manage.py runserver

Com Uvicorn (modo ASGI, recomendado para desenvolvimento rápido):
uvicorn core.asgi:application --reload

🌐 O backend estará disponível em: http://127.0.0.1:8000/

🧠 Tecnologias Utilizadas:
🐍 Python 3.10+
🦄 Django 5+
⚙️ Django REST Framework / Django Ninja
💾 SQLite (banco de dados padrão)
📡 API REST para comunicação com o frontend
🧭 Streamlit (interface gráfica do sistema)

👨‍🏫 Autor:
Bruno Ambrosio
📍 Sudoeste - DF, Brasil
🎓 Estudante de Ciência de Dados e Inteligência Artificial — Ibmec DF
🐙 GitHub: https://github.com/BrunoAmbrosioAbs
📧 Email: brunoaabs12@gmail.com