from decimal import Decimal

from registro_financeiro.infrastructure.repository import RepositorioFinanceiro


class SomarGastos:
    def __init__(self, repository: RepositorioFinanceiro):
        self.repository = repository

    def executar_soma(self):
        registros = self.repository.mostrar_registro()
        return sum(Decimal(str(registro["valor"])) for registro in registros)
