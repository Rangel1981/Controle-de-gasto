from registro_financeiro.infrastructure.repository import RepositorioFinanceiro


class DeleteGasto:
    def __init__(self, repository: RepositorioFinanceiro):
        self.repository = repository

    def deletar_registro(self, id_gasto: str) -> bool:
        return self.repository.remover_registro(id_gasto)
