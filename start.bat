@echo off
TITLE Servidor Mapa de Incendios

echo "============================================="
echo "  INICIANDO PROJETO MAPA DE INCENDIOS DJANGO  "
echo "============================================="
echo.

REM --- 1. Criar Ambiente Virtual (se nao existir) ---
IF NOT EXIST "venv" (
echo "Criando ambiente virtual (venv)..."
python -m venv venv
IF %ERRORLEVEL% NEQ 0 (
echo "ERRO: Python nao encontrado. Verifique se o Python esta instalado e no PATH."
pause
exit /b
)
) ELSE (
echo "Ambiente virtual (venv) ja existe."
)

REM --- 2. Ativar Ambiente Virtual ---
echo "Ativando ambiente virtual..."
call venv\Scripts\activate

REM --- 3. Instalar Dependencias ---
echo "Instalando dependencias do requirements.txt..."
pip install -r requirements.txt
IF %ERRORLEVEL% NEQ 0 (
echo "ERRO: Falha ao instalar dependencias."
pause
exit /b
)

REM --- 4. Preparar Banco de Dados ---
echo "Preparando o banco de dados (migracoes)..."
python manage.py makemigrations incendios
python manage.py migrate
IF %ERRORLEVEL% NEQ 0 (
echo "ERRO: Falha ao migrar o banco de dados."
pause
exit /b
)

REM --- 5. Rodar o Servidor ---
echo "============================================="
echo "   Servidor iniciado com sucesso!"
echo "   Acesse https://www.google.com/search?q=http://127.0.0.1:8000/ no seu navegador."
echo "   Pressione CTRL+C nesta janela para parar o servidor."
echo "============================================="
python manage.py runserver

pause