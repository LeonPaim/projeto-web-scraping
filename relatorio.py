import pandas as pd
import matplotlib.pyplot as plt

class GeradorRelatorio:

    def __init__(self, caminho_excel="resultado_scraping.xlsx"):
        self.caminho_excel = caminho_excel
        self.df = self.carregar_dados()

    # ============================================================
    #   CARREGAR EXCEL E PREPARAR DADOS
    # ============================================================
    def carregar_dados(self):
        print("📥 Carregando arquivo Excel...")
        df = pd.read_excel(self.caminho_excel)

        df["Preço"] = (
            df["Preço"]
            .astype(str)
            .str.replace("R$", "", regex=False)
            .str.replace(".", "", regex=False)
            .str.replace(",", ".", regex=False)
            .astype(float)
        )

        print("✔ Dados carregados!")
        return df

    # ============================================================
    #   GERAR RELATÓRIO DE ESTATÍSTICAS
    # ============================================================
    def gerar_resumo(self):
        print("\n Gerando estatísticas...")

        total_itens = len(self.df)
        preco_medio = self.df["Preço"].mean()
        preco_min = self.df["Preço"].min()
        preco_max = self.df["Preço"].max()

        top_caros = self.df.nlargest(5, "Preço")
        top_baratos = self.df.nsmallest(5, "Preço")

        resumo = {
            "Total de itens coletados": total_itens,
            "Preço médio": round(preco_medio, 2),
            "Preço mínimo": preco_min,
            "Preço máximo": preco_max
        }

        print("\n===== RELATÓRIO =====")
        for k, v in resumo.items():
            print(f"{k}: {v}")

        print("\n===== TOP 5 MAIS CAROS =====")
        print(top_caros[["Título", "Preço"]])

        print("\n===== TOP 5 MAIS BARATOS =====")
        print(top_baratos[["Título", "Preço"]])

        return resumo, top_caros, top_baratos

    # ============================================================
    #   GRÁFICOS (OPCIONAL)
    # ============================================================
    def gerar_grafico(self):
        print("Gerando gráfico de distribuição de preços...")

        plt.figure(figsize=(10, 5))
        plt.hist(self.df["Preço"], bins=20, color="royalblue", edgecolor="black")
        plt.title("Distribuição de Preços")
        plt.xlabel("Preço (R$)")
        plt.ylabel("Quantidade de produtos")
        plt.grid(axis="y", linestyle="--", alpha=0.5)
        plt.savefig("grafico_precos.png")

        print("📌 Gráfico salvo como: grafico_precos.png")

    # ============================================================
    #   EXPORTAR RELATÓRIO COMO EXCEL
    # ============================================================
    def salvar_relatorio_excel(self):
        print("Salvando relatório completo")

        resumo, top_caros, top_baratos = self.gerar_resumo()

        with pd.ExcelWriter("relatorio_final.xlsx") as writer:
            self.df.to_excel(writer, sheet_name="Dados Brutos", index=False)
            pd.DataFrame([resumo]).to_excel(writer, sheet_name="Resumo", index=False)
            top_caros.to_excel(writer, sheet_name="Top 5 Caros", index=False)
            top_baratos.to_excel(writer, sheet_name="Top 5 Baratos", index=False)

        print("✔ Relatório Excel salvo como: relatorio_final.xlsx")


# ============================================================
#   EXECUTAR RELATÓRIO DIRETO
# ============================================================
if __name__ == "__main__":
    rel = GeradorRelatorio()
    rel.salvar_relatorio_excel()
    rel.gerar_grafico()
