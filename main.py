import customtkinter as ctk
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import subprocess
import os
import time
import re
from datetime import datetime
from tkinter import filedialog, messagebox


class WebScrapingV74:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Web Scraping v7.4")

        # --- LÓGICA PARA CENTRALIZAR A TELA ---
        largura_janela = 600
        altura_janela = 580

        # Obtém as dimensões da tela do usuário
        largura_tela = self.root.winfo_screenwidth()
        altura_tela = self.root.winfo_screenheight()

        # Calcula a posição X e Y para o centro
        pos_x = (largura_tela // 2) - (largura_janela // 2)
        pos_y = (altura_tela // 2) - (altura_janela // 2)

        # Define a geometria: "Largura x Altura + PosX + PosY"
        self.root.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")

        ctk.set_appearance_mode("dark")
        self.dados_finais = []
        self.setup_ui()

    def setup_ui(self):
        ctk.CTkLabel(self.root, text="Web Scraping v7.4",
                     font=("Arial", 22, "bold"), text_color="#3498db").pack(pady=20)

        self.btn_chrome = ctk.CTkButton(self.root, text="1. ABRIR NAVEGADOR SEGURO",
                                        fg_color="#e67e22", hover_color="#d35400",
                                        height=45, command=self.abrir_chrome)
        self.btn_chrome.pack(pady=10)

        self.btn_extrair = ctk.CTkButton(self.root, text="2. CARREGAR TUDO E EXTRAIR",
                                         fg_color="#27ae60", hover_color="#219150",
                                         height=45, command=self.executar_fluxo_total)
        self.btn_extrair.pack(pady=20)

        self.status_label = ctk.CTkLabel(self.root, text="Status: Aguardando Comando", text_color="white")
        self.status_label.pack(pady=10)

        self.counter_label = ctk.CTkLabel(self.root, text="Produtos detectados: 0", font=("Arial", 14, "bold"))
        self.counter_label.pack(pady=5)

        # CRÉDITOS DO DESENVOLVEDOR
        ctk.CTkLabel(self.root, text="Desenvolvido por Jackson",
                     font=("Arial", 12, "italic"), text_color="#95a5a6").pack(side="bottom", pady=15)

    def abrir_chrome(self):
        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        if not os.path.exists(chrome_path):
            chrome_path = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

        user_data = os.path.join(os.getcwd(), "chrome_profile")
        if not os.path.exists(user_data): os.makedirs(user_data)

        comando = f'"{chrome_path}" --remote-debugging-port=9222 --user-data-dir="{user_data}"'
        try:
            subprocess.Popen(comando, shell=True)
            self.status_label.configure(text="Status: Chrome Aberto. Navegue até o site.", text_color="#f1c40f")
        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao abrir Chrome: {e}")

    def executar_fluxo_total(self):
        self.status_label.configure(text="Status: Varrendo página...", text_color="cyan")
        self.root.update()

        opts = Options()
        opts.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

        try:
            driver = webdriver.Chrome(options=opts)
            total_anterior = 0
            tentativas_parado = 0

            while tentativas_parado < 6:
                driver.execute_script("window.scrollBy(0, 2000);")
                time.sleep(2.5)

                itens_atuais = driver.execute_script(
                    "return document.querySelectorAll('.product-item, article, [data-product-id]').length;"
                )
                self.counter_label.configure(text=f"Produtos detectados: {itens_atuais}")
                self.root.update()

                if itens_atuais > total_anterior:
                    total_anterior = itens_atuais
                    tentativas_parado = 0
                else:
                    driver.execute_script("window.scrollBy(0, -600);")
                    time.sleep(1)
                    driver.execute_script("window.scrollBy(0, 1000);")
                    try:
                        botao = driver.find_element(By.CSS_SELECTOR, "button.load-more, .btn-load-more")
                        driver.execute_script("arguments[0].click();", botao)
                    except:
                        pass
                    tentativas_parado += 1

            script_js = """
            let results = [];
            let items = document.querySelectorAll('.product-item, article, [data-product-id], .item');

            items.forEach(el => {
                try {
                    let nome = el.querySelector('h2, h3, [class*="name"], .title')?.innerText.trim() || "";
                    let todos_precos = [];
                    let matches = el.innerText.match(/R\\$\\s?\\d+\\.?\\d*,\\d{2}/g) || [];
                    let texto_completo = el.innerText;

                    matches.forEach(preco => {
                        let regex_parcela = new RegExp('[0-9]x\\\\s?' + preco.replace('$', '\\\\$'), 'i');
                        if (!regex_parcela.test(texto_completo)) {
                            todos_precos.push(preco);
                        }
                    });

                    if(nome && todos_precos.length > 0) {
                        let p_real = "";
                        let p_promo = "";
                        if (todos_precos.length >= 2) {
                            p_real = todos_precos[0];
                            p_promo = todos_precos[1];
                        } else {
                            p_real = todos_precos[0];
                            p_promo = "Sem Desconto";
                        }
                        results.push({ nome, p_real, p_promo });
                    }
                } catch(e) {}
            });
            return results;
            """

            dados_raw = driver.execute_script(script_js)
            self.processar_resultados(dados_raw)

        except Exception as e:
            messagebox.showerror("Erro", f"Erro na conexão: {e}")

    def processar_resultados(self, lista):
        if not lista:
            self.status_label.configure(text="Status: 0 itens encontrados.", text_color="red")
            return

        hoje = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.dados_finais = []

        for item in lista:
            nome = item['nome']
            vol = re.search(r'(\d+\s?(ml|g|kg|l|un))', nome, re.IGNORECASE)

            self.dados_finais.append({
                "Nome do Produto": nome,
                "Marca": nome.split(' ')[0],
                "Volumetria": vol.group(0) if vol else "N/D",
                "Preço Real (Base)": item['p_real'],
                "Preço Promocional": item['p_promo'],
                "Empresa": "Beleza na Web",
                "Data Consulta": hoje
            })

        df = pd.DataFrame(self.dados_finais).drop_duplicates(subset=['Nome do Produto', 'Preço Promocional'])
        self.status_label.configure(text=f"Status: {len(df)} itens extraídos!", text_color="#2ecc71")

        path = filedialog.asksaveasfilename(defaultextension=".xlsx",
                                            initialfile=f"WebScraping_v74_{datetime.now().strftime('%d_%m')}")
        if path:
            df.to_excel(path, index=False)
            messagebox.showinfo("Sucesso", f"WebScrapingV74: Planilha salva com {len(df)} itens!")


if __name__ == "__main__":
    app = WebScrapingV74()
    app.root.mainloop()