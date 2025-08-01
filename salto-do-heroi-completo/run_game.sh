echo "Iniciando Salto do Herói..."

if ! command -v python3 &> /dev/null; then
    echo "Python 3 não encontrado. Por favor, instale o Python 3."
    exit 1
fi

if ! python3 -c "import pgzero" 2>/dev/null; then
    echo "Instalando dependências..."
    pip3 install -r requirements.txt
fi

python3 main.py
