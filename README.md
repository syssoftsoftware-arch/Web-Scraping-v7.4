Web Scraping v7.4
Sistema automatizado para monitoramento e extração de dados de e-commerce, focado em análise de preços (Real vs. Promocional). Desenvolvido para facilitar a comparação de inventário e auditoria de descontos.

Status do Projeto: 🚀 Concluído e funcional.

👨‍💻 Desenvolvedor
Desenvolvido por Jackson

✨ Funcionalidades
Extração Inteligente de Preços: Distingue automaticamente o Preço Real (Riscado) do Preço Promocional (Negrito).

Infinite Scroll (V7.4): Bypass no limite de carregamento de páginas (vence a barreira dos 36 itens iniciais).

Detecção de Volumetria: Extrai automaticamente o volume do produto (ex: 50ml, 100g) via Regex.

Navegador Seguro: Utiliza o protocolo de depuração do Chrome para evitar bloqueios de robôs.

Interface Moderna: Construído com CustomTkinter para uma experiência de usuário limpa e centralizada.

Exportação Direta: Gera planilhas Excel (.xlsx) prontas para análise.

🛠️ Tecnologias Utilizadas
Python 3.x

Selenium: Automação de navegador.

CustomTkinter: Interface gráfica (GUI) moderna.

Pandas: Manipulação e exportação de dados.

Regex: Tratamento de strings e extração de padrões monetários.

🚀 Como Executar o Projeto
Pré-requisitos
Python instalado.

Google Chrome instalado.

1. Clonar o repositório
Bash
git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
cd NOME_DO_REPOSITORIO
2. Instalar dependências
Bash
pip install selenium pandas customtkinter openpyxl
3. Rodar a aplicação
Bash
python seu_arquivo.py

📖 Como Usar o Sistema
Abrir Navegador: Clique no botão "1. ABRIR NAVEGADOR SEGURO". Uma instância do Chrome será aberta.

Navegação: No Chrome aberto, vá até a página da categoria que deseja extrair (ex: Perfumes, Maquiagem).

Extração: Com a página carregada, clique no botão "2. CARREGAR TUDO E EXTRAIR" no sistema.

Monitoramento: O sistema mostrará o contador de "Produtos detectados". Aguarde ele rolar a página automaticamente até o fim.

Salvar: Ao final, uma janela abrirá para você escolher onde salvar sua planilha Excel.

📦 Gerar Executável (.exe)
Para gerar o executável para Windows, utilize o comando:

Bash
pyinstaller --noconfirm --onefile --windowed --add-data "CAMINHO_DO_CUSTOMTKINTER;customtkinter/" seu_arquivo.py
📄 Licença
Este projeto está sob a licença MIT
