from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time

class WebScraper:
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        self.produtos = []

    # ============================================================
    #        FUNÇÃO PARA COLETAR DADOS DE UM CARD DE PRODUTO
    # ============================================================
    def extrair_dados_produto(self, card):
        try:
            titulo = card.find_element(By.CSS_SELECTOR, ".productLink").text.strip()
        except:
            titulo = "Sem título"

        try:
            preco = card.find_element(By.CSS_SELECTOR, ".priceCard").text.strip()
        except:
            preco = "Sem preço"

        try:
            link = card.find_element(By.CSS_SELECTOR, ".productLink").get_attribute("href")
        except:
            link = "Sem link"

        self.produtos.append({"Título": titulo, "Preço": preco, "Link": link})


    # ============================================================
    #                     KABUM COM FILTRO
    # ============================================================
    def navegar_kabum(self):
        print("\n=== INICIANDO NAVEGAÇÃO NO KABUM (COM FILTRO) ===")

        preco_min = 3000
        preco_max = 6000

        page = 1
        MAX_PAGES = 10  # segurança para loops infinitos, colocamos apenas 10 para agilizar o processo de busca, geralmente o KABUM vincula muitos itens a mesma palavra.

        while page <= MAX_PAGES:
            url = f"https://www.kabum.com.br/computadores/notebooks?pagina=1&precoMinimo={preco_min}&precoMaximo={preco_max}&page_number={page}"

            print(f"➡ Página Kabum (filtrada): {page} — {url}")
            self.driver.get(url)
            time.sleep(2)

            # verificar fim da paginação
            cards = self.driver.find_elements(By.CSS_SELECTOR, ".productCard")
            if not cards:
                print("❌ Não há mais páginas no Kabum.")
                break

            for card in cards:
                self.extrair_dados_produto(card)

            page += 1

        print("✔ Kabum finalizado!\n")


    # ============================================================
    #                     EFACIL COM CHECKBOX
    # ============================================================
    def navegar_efacil(self):
        print("\n=== INICIANDO NAVEGAÇÃO NO EFACIL (COM FILTRO) ===")

        self.driver.get("https://www.efacil.com.br/loja/busca/?searchTerm=notebook")
        time.sleep(3)

        # ------------------------------
        # APLICAR CHECKBOX DO PREÇO (O SITE DA EFÁCIL DEIXA OS PREÇOS JÁ SETADOS POR CHECK-BOX, NÃO SENDO POSSÍVEL COLOCAR O PREÇO EXATO DE 3000 E 6000 COMO MÍNIMO E MÁXIMO)
        # ------------------------------
        try:
            faixa_checkbox = self.driver.find_element(
                By.XPATH,
                "//label[contains(., '1.000,00 a 5.240,00')]"
            )
            self.driver.execute_script("arguments[0].click();", faixa_checkbox)
            print("✔ Filtro aplicado no Efacil (faixa 1.000 a 5.240)!")
            time.sleep(3)

        except Exception as e:
            print("⚠ Não foi possível clicar no filtro do Efacil:", e)
            print("   Continuando SEM filtro.\n")

        # ------------------------------
        # PAGINAÇÃO NO EFACIL
        # ------------------------------
        page = 1
        while True:
            print(f"➡ Página Efacil (filtrada): {page}")

            cards = self.driver.find_elements(By.CSS_SELECTOR, ".ProductCardstyle__Card-sc-1")

            if not cards:
                print("❌ Não há mais páginas no Efacil.")
                break

            for card in cards:
                self.extrair_dados_produto(card)

            # botão de próxima página
            try:
                proximo = self.driver.find_element(By.XPATH, "//a[contains(., 'Próxima')]")
                self.driver.execute_script("arguments[0].click();", proximo)
                page += 1
                time.sleep(2)
            except:
                print("✔ Fim da paginação no Efacil.")
                break

    # ============================================================
    #                     GERAÇÃO DO EXCEL
    # ============================================================
    def gerar_excel(self):
        df = pd.DataFrame(self.produtos)
        df.to_excel("resultado_scraping.xlsx", index=False)
        print("\n📁 Arquivo Excel gerado com sucesso: resultado_scraping.xlsx\n")

    # ============================================================
    #                     EXECUÇÃO TOTAL
    # ============================================================
    def executar(self):
        try:
            self.navegar_kabum()
            self.navegar_efacil()
            self.gerar_excel()
        finally:
            print("Encerrando o navegador...")
            self.driver.quit()


# ============================================================
#                     INICIAR O SCRAPER
# ============================================================
if __name__ == "__main__":
    bot = WebScraper()
    bot.executar()
