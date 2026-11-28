from registro_financeiro.infrastructure.repository import RepositorioFinanceiro


class ExibirGasto:
    def __init__(self, repository: RepositorioFinanceiro):
        self.repository = repository

    def executar(self) -> dict:
        dados = self.repository.mostrar_registro()
        return dados
