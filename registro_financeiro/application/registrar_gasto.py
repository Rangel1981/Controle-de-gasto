from datetime import date, datetime
from decimal import Decimal, InvalidOperation
import json
from uuid import uuid4

from registro_financeiro.domain.entities import ControleFinanceiro
from registro_financeiro.infrastructure.repository import RepositorioFinanceiro


class RegistrarGastoUser:
    def __init__(self, repository: RepositorioFinanceiro):
        self.repository = repository

    def executar(
        self, titulo: str, valor: Decimal, descricao: str, data: date
    ) -> ControleFinanceiro:
        novo_registro = ControleFinanceiro(
            id=str(uuid4()),
            titulo=titulo,
            valor=valor,
            descricao=descricao,
            data=data,
        )
        self.repository.salvar_registro(novo_registro)
        return novo_registro

    def _fluxo_registro(self) -> str | None:
        titulo = input("Digite o titulo do gasto: ")
        try:
            valor = Decimal(input("Valor gastado: ").replace(",", "."))
        except InvalidOperation:
            print("Erro: Valor numérico inválido.")
            return None

        descricao = input("Descreva o que gastou: ")
        texto = input("Digite uma data (dd/mm/aaaa): ")

        try:
            data = datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            print("Erro: Data inválida. Use o formato dd/mm/aaaa.")
            return None

        gasto_salvo = self.executar(
            titulo=titulo, valor=valor, descricao=descricao, data=data
        )
        return (
            f"Sucesso! O gasto '{gasto_salvo.titulo}' foi registrado: "
            f"R$ {gasto_salvo.valor} | {gasto_salvo.descricao} | {gasto_salvo.data}"
        )

    def _exibir_registro(self) -> None:
        try:
            with open("financeiro.json", "r", encoding="utf-8") as f:
                dados = json.load(f)
                print(dados)
        except FileNotFoundError:
            print("Nenhum registro encontrado.")

    def _exibir_soma_gasto(self) -> None:
        try:
            with open("financeiro.json", "r", encoding="utf-8") as f:
                dados = json.load(f)
                total = sum(Decimal(str(item["valor"])) for item in dados)
                print(f"Total gasto: R$ {total:.2f}")
        except (FileNotFoundError, KeyError, InvalidOperation) as erro:
            print(f"Erro ao calcular soma: {erro}")
