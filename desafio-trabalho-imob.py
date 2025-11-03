import csv
from abc import ABC, abstractmethod

# Classe abstrata para imóveis
class Imovel(ABC):
    def __init__(self, tipo: str, quartos: int, tem_garagem: bool, tem_criancas: bool):
        self.tipo = tipo
        self.quartos = quartos
        self.tem_garagem = tem_garagem
        self.tem_criancas = tem_criancas

    @abstractmethod
    def calcular_valor_base(self) -> float:
        pass

    @abstractmethod
    def calcular_adicional_quartos(self) -> float:
        pass

    @abstractmethod
    def calcular_adicional_garagem(self) -> float:
        pass

    def calcular_desconto(self, valor: float) -> float:
        if self.tipo == "Apartamento" and not self.tem_criancas:
            return valor * 0.05  # Desconto de 5%
        return 0.0

    def calcular_aluguel(self) -> float:
        valor_base = self.calcular_valor_base()
        adicional_quartos = self.calcular_adicional_quartos()
        adicional_garagem = self.calcular_adicional_garagem()
        valor_total = valor_base + adicional_quartos + adicional_garagem
        desconto = self.calcular_desconto(valor_total)
        return valor_total - desconto

# Classe para Apartamentos
class Apartamento(Imovel):
    def calcular_valor_base(self) -> float:
        return 700.0 * self.quartos

    def calcular_adicional_quartos(self) -> float:
        if self.quartos > 1:
            return 200.0
        return 0.0

    def calcular_adicional_garagem(self) -> float:
        return 300.0 if self.tem_garagem else 0.0

# Classe para Casas
class Casa(Imovel):
    def calcular_valor_base(self) -> float:
        return 900.0 * self.quartos

    def calcular_adicional_quartos(self) -> float:
        if self.quartos > 1:
            return 250.0
        return 0.0

    def calcular_adicional_garagem(self) -> float:
        return 300.0 if self.tem_garagem else 0.0

# Classe para Estúdios
class Estudio(Imovel):
    def __init__(self, tem_garagem: bool, vagas_adicionais: int = 0):
        super().__init__("Estúdio", 1, tem_garagem, False)
        self.vagas_adicionais = vagas_adicionais

    def calcular_valor_base(self) -> float:
        return 1200.0

    def calcular_adicional_quartos(self) -> float:
        return 0.0

    def calcular_adicional_garagem(self) -> float:
        if self.tem_garagem:
            return 250.0 + (60.0 * self.vagas_adicionais)
        return 0.0

# Classe para gerar o orçamento
class Orçamento:
    def __init__(self, imovel: Imovel):
        self.imovel = imovel
        self.valor_contrato = 2000.0
        self.parcelas_contrato = 5

    def gerar_parcelas(self) -> list[dict]:
        valor_aluguel = self.imovel.calcular_aluguel()
        valor_parcela_contrato = self.valor_contrato / self.parcelas_contrato
        parcelas = []
        for mes in range(1, 13):
            parcela = {
                "Mês": f"Mês {mes}",
                "Valor Aluguel": f"R$ {valor_aluguel:.2f}",
                "Valor Contrato": (
                    f"R$ {valor_parcela_contrato:.2f}"
                    if mes <= self.parcelas_contrato
                    else "-"
                ),
            }
            parcelas.append(parcela)
        return parcelas

    def salvar_csv(self, caminho_arquivo: str):
        parcelas = self.gerar_parcelas()
        with open(caminho_arquivo, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["Mês", "Valor Aluguel", "Valor Contrato"])
            writer.writeheader()
            writer.writerows(parcelas)

# Função para coletar inputs do usuário
def coletar_dados_imovel() -> Imovel:
    print("=== Gerador de Orçamento de Aluguel ===")
    print("Escolha o tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    tipo_imovel = input("Digite o número da opção: ")

    if tipo_imovel == "1":
        quartos = int(input("Quantos quartos? "))
        tem_garagem = input("Possui garagem? (s/n): ").lower() == "s"
        tem_criancas = input("Possui crianças? (s/n): ").lower() == "s"
        return Apartamento("Apartamento", quartos, tem_garagem, tem_criancas)

    elif tipo_imovel == "2":
        quartos = int(input("Quantos quartos? "))
        tem_garagem = input("Possui garagem? (s/n): ").lower() == "s"
        tem_criancas = input("Possui crianças? (s/n): ").lower() == "s"
        return Casa("Casa", quartos, tem_garagem, tem_criancas)

    elif tipo_imovel == "3":
        tem_garagem = input("Possui garagem? (s/n): ").lower() == "s"
        if tem_garagem:
            vagas_adicionais = int(input("Quantas vagas adicionais além das 2 inclusas? "))
        else:
            vagas_adicionais = 0
        return Estudio(tem_garagem, vagas_adicionais)

    else:
        print("Opção inválida. Tente novamente.")
        return coletar_dados_imovel()

# Função principal
if __name__ == "__main__":
    imovel = coletar_dados_imovel()
    orcamento = Orçamento(imovel)
    nome_arquivo = f"orcamento_{imovel.tipo.lower()}.csv"
    orcamento.salvar_csv(nome_arquivo)
    print(f"Orçamento gerado e salvo em '{nome_arquivo}'!")
