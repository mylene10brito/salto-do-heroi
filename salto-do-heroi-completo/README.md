# 🎮 Salto do Herói

##  Objetivo

Chegue até a meta dourada no final da tela coletando moedas e evitando os inimigos vermelhos. Você tem 3 vidas e tempo limitado para completar cada nível!

##  Funcionalidades

-  **Sprites animados** - Herói e inimigos com animações fluidas
-  **Sistema de áudio completo** - Música de fundo e efeitos sonoros
-  **Sistema de pontuação** - Colete moedas e ganhe pontos extras por tempo
-  **Sistema de vidas** - 3 vidas com invulnerabilidade temporária
-  **Recordes** - Sistema de melhor pontuação
-  **Controles intuitivos** - Movimento fluido e pulo responsivo
-  **Controle de áudio** - Ligue/desligue sons no menu

## Como Jogar

### Controles:
- **← →** : Mover para esquerda/direita
- **Espaço** : Pular
- **R** : Reiniciar (quando morrer)
- **ESC** : Voltar ao menu
- **Mouse** : Navegar nos menus

### Objetivo:
1. Mova-se pela tela evitando os inimigos vermelhos
2. Colete as moedas douradas ($) para ganhar pontos
3. Chegue até a META dourada no final da tela
4. Complete antes que o tempo acabe!

## Instalação e Execução

### Pré-requisitos:
- Python 3.8 ou superior
- pip (gerenciador de pacotes do Python)

### Passos:

1. **Clone o repositório:**
```bash
git clone https://github.com/mylene10brito/salto-do-heroi.git
cd salto-do-heroi
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Execute o jogo:**

**Windows:**
```bash
python main.py
# ou use o script
.\run_game.bat
```

**Linux/Mac:**
```bash
python3 main.py
```


## Tecnologias Utilizadas

- **Python 3.8+** - Linguagem de programação
- **Pygame Zero** - Framework para desenvolvimento de jogos
- **Pygame** - Biblioteca de jogos (dependência do Pygame Zero)

## Assets

- Sprites personalizados para herói e inimigos
- Efeitos sonoros e música de fundo
- Interface gráfica intuitiva

## Solução de Problemas

### Problema: "pygame não encontrado"
```bash
pip install pygame pgzero
```

### Problema: "Arquivo de som não encontrado"
- Verifique se as pastas `music/` e `sounds/` estão presentes
- Certifique-se de que os arquivos `.ogg` estão nas pastas corretas

### Problema: "Imagem não encontrada"
- Verifique se a pasta `images/` contém todos os arquivos `.png`
- Os nomes dos arquivos devem corresponder exatamente aos do código


**Não esqueça de dar uma estrela se você gostou do projeto!** 
