from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import time


class Scraper:
    def __init__(self):
        # Configuração do Chrome
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )

    # --------------------------
    # PAGINAÇÃO KABUM
    # --------------------------
    def navegar_kabum(self):
        print("\n=== INICIANDO NAVEGAÇÃO NO KABUM ===")

        url = "https://www.kabum.com.br/computadores/notebooks"
        self.driver.get(url)
        time.sleep(0.7)

        page = 1

        while True:
            print(f"➡ Página Kabum: {page}")

            # Aqui, a próxima dupla vai extrair os dados
            # -----------------------------------------
            # EX.: dados = driver.find_elements(...)
            # -----------------------------------------

            try:
                # Botão "Próxima página"
                next_btn = self.driver.find_element(
                    By.XPATH,
                    "//a[contains(@class,'next')]"
                )
                self.driver.execute_script("arguments[0].click();", next_btn)
                time.sleep(0.7)
                page += 1

            except NoSuchElementException:
                print("❌ Não há mais páginas no Kabum.")
                break

    # --------------------------
    # PAGINAÇÃO EFACIL
    # --------------------------
    def navegar_efacil(self):
        print("\n=== INICIANDO NAVEGAÇÃO NO EFACIL ===")

        url = "https://www.efacil.com.br/loja/busca/?searchTerm=notebook"
        self.driver.get(url)
        time.sleep(0.7)

        page = 1

        while True:
            print(f"➡ Página Efacil: {page}")

            # Aqui também será feita a extração por outra dupla
            # --------------------------------------------------

            try:
                next_btn = self.driver.find_element(
                    By.XPATH,
                    "//a[contains(text(),'Próxima')]"
                )
                self.driver.execute_script("arguments[0].click();", next_btn)
                time.sleep(0.7)
                page += 1

            except NoSuchElementException:
                print("❌ Não há mais páginas no Efacil.")
                break

    # --------------------------
    # FINALIZAÇÃO
    # --------------------------
    def finalizar(self):
        print("\nEncerrando o navegador...")
        self.driver.quit()


if __name__ == "__main__":
    bot = Scraper()

    bot.navegar_kabum()
    bot.navegar_efacil()

    bot.finalizar()
