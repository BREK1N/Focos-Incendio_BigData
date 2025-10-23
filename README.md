Mapa de Focos de Incêndio - Projeto Django

Este é um projeto Django para importar, armazenar e visualizar focos de incêndio no Brasil a partir de grandes arquivos CSV.

1. Como Rodar o Projeto (Método Fácil - Windows)

Este projeto inclui um script (iniciar_projeto.bat) que automatiza toda a configuração.

Pré-requisito: Ter o Python 3.10+ instalado no seu Windows.

Execute o Script:

Basta dar dois cliques no arquivo iniciar_projeto.bat.

(Se o Windows Defender bloquear, clique em "Mais informações" > "Executar assim mesmo").

O que o script faz:

Cria um ambiente virtual (venv) se ele não existir.

Instala todas as dependências do requirements.txt.

Prepara o banco de dados (SQLite) com as migrações.

Inicia o servidor Django.

Acesse o Mapa:

Após o script terminar, abra seu navegador e acesse:

http://127.0.0.1:8000/

IMPORTANTE: O mapa aparecerá vazio! Você precisa importar os dados. Veja a próxima seção.

2. Como Importar os Dados (Passo Obrigatório)

O servidor precisa estar rodando (passo 1), mas você precisa de um segundo terminal para importar os dados do seu CSV.

Na pasta do projeto (mapa_incendios_projeto/), abra um novo Prompt de Comando ou PowerShell. (Não feche o terminal que está rodando o servidor).

Ative o ambiente virtual (venv) neste novo terminal:

.\venv\Scripts\activate


Use o comando de importação, passando o caminho completo do seu arquivo CSV.
(O script foi feito para ler o arquivo focos_incendio.csv que você enviou).

Exemplo:

python manage.py importar_csv "C:\Users\SeuNome\Downloads\focos_incendio.csv"


(Dica: Arraste e solte o arquivo CSV na janela do terminal para colar o caminho completo).

Aguarde a importação. O script mostrará o progresso "Lote X/Y processado...".

Quando terminar, atualize a página do mapa (http://127.0.0.1:8000/) no seu navegador. Os focos de incêndio aparecerão.

3. Como Rodar o Projeto (Método Manual)

Se preferir não usar o .bat, siga os passos manuais:

Abra um terminal e crie o ambiente virtual:

python -m venv venv


Ative o ambiente:

.\venv\Scripts\activate


Instale as dependências:

pip install -r requirements.txt


Prepare o banco de dados:

python manage.py makemigrations incendios
python manage.py migrate


Rode o servidor:

python manage.py runserver


Siga o Passo 2 (Importar os Dados) em um terminal separado.

4. Estrutura de Arquivos

mapa_incendios_projeto/
├── mapa_incendios/         <-- Pasta do PROJETO
│   ├── settings.py
│   └── urls.py
├── incendios/              <-- Pasta do APP
│   ├── models.py           (Define o banco de dados)
│   ├── views.py            (Controla a página do mapa e a API)
│   ├── urls.py             (Rotas do app)
│   ├── management/
│   │   └── commands/
│   │       └── importar_csv.py (Script de importação "Big Data")
│   └── templates/
│       └── incendios/
│           └── mapa.html       (O frontend do mapa)
├── manage.py
├── requirements.txt
└── iniciar_projeto.bat     <-- Script de inicialização rápida


5. Próximos Passos (Big Data Real)

Banco de Dados: Para produção, substitua o SQLite por PostgreSQL com a extensão PostGIS. Isso permite consultas geoespaciais complexas.

API: A API atual (/api/focos/) envia todos os pontos de um estado. Para milhões de focos, o ideal é implementar clustering no lado do servidor ou paginação baseada nos limites (bounds) do mapa.

Cache: Use Redis ou Memcached para armazenar em cache as consultas de API.