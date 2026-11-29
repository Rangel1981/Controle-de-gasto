import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk

from registro_financeiro.application.delete_gasto import DeleteGasto
from registro_financeiro.application.exibir_gasto import ExibirGasto
from registro_financeiro.application.registrar_gasto import RegistrarGastoUser
from registro_financeiro.application.somar_gasto import SomarGastos
from registro_financeiro.infrastructure.repository import RepositorioFinanceiro


def pasta_aplicacao() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[1]


class Aplicacao:
    def __init__(self):
        caminho_json = pasta_aplicacao() / "financeiro.json"
        self.repositorio = RepositorioFinanceiro(str(caminho_json))
        self.registrar_gasto = RegistrarGastoUser(self.repositorio)
        self.exibir_gasto = ExibirGasto(self.repositorio)
        self.somar_gastos = SomarGastos(self.repositorio)
        self.delete_gasto = DeleteGasto(self.repositorio)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.janela = ctk.CTk()
        self.janela.title("Controle de Gastos")
        self.janela.geometry("1050x680")
        self.janela.minsize(900, 600)

        self.criar_interface()
        self.atualizar_lista()

    def criar_interface(self):
        header = ctk.CTkFrame(self.janela, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(25, 10))
        ctk.CTkLabel(
            header, text="💰 Controle de Gastos", font=("Arial", 30, "bold")
        ).pack(anchor="w")
        ctk.CTkLabel(
            header, text="Organize suas despesas de forma simples", font=("Arial", 14)
        ).pack(anchor="w", pady=(3, 0))

        card = ctk.CTkFrame(self.janela, corner_radius=16)
        card.pack(fill="x", padx=30, pady=10)
        ctk.CTkLabel(card, text="TOTAL DE GASTOS", font=("Arial", 13)).pack(
            pady=(15, 0)
        )
        self.label_total = ctk.CTkLabel(
            card, text="R$ 0,00", font=("Arial", 32, "bold")
        )
        self.label_total.pack(pady=(0, 15))

        principal = ctk.CTkFrame(self.janela, fg_color="transparent")
        principal.pack(fill="both", expand=True, padx=30, pady=(10, 25))

        formulario = ctk.CTkFrame(principal, corner_radius=16, width=300)
        formulario.pack(side="left", fill="y", padx=(0, 15))
        formulario.pack_propagate(False)
        ctk.CTkLabel(formulario, text="Novo gasto", font=("Arial", 22, "bold")).pack(
            pady=(22, 20)
        )

        self.input_titulo = ctk.CTkEntry(
            formulario, width=250, height=38, placeholder_text="Título"
        )
        self.input_titulo.pack(pady=7)
        self.input_valor = ctk.CTkEntry(
            formulario, width=250, height=38, placeholder_text="Valor (ex.: 49,90)"
        )
        self.input_valor.pack(pady=7)
        self.input_descricao = ctk.CTkEntry(
            formulario, width=250, height=38, placeholder_text="Descrição"
        )
        self.input_descricao.pack(pady=7)
        self.input_data = ctk.CTkEntry(
            formulario, width=250, height=38, placeholder_text="Data (dd/mm/aaaa)"
        )
        self.input_data.pack(pady=7)
        ctk.CTkButton(
            formulario,
            text="Adicionar gasto",
            width=250,
            height=42,
            command=self.adicionar_gasto,
        ).pack(pady=(20, 8))
        ctk.CTkButton(
            formulario,
            text="Limpar",
            width=250,
            height=38,
            fg_color="transparent",
            border_width=1,
            command=self.limpar_formulario,
        ).pack()

        lista_frame = ctk.CTkFrame(principal, corner_radius=16)
        lista_frame.pack(side="right", fill="both", expand=True)
        topo = ctk.CTkFrame(lista_frame, fg_color="transparent")
        topo.pack(fill="x", padx=18, pady=(15, 5))
        ctk.CTkLabel(topo, text="Gastos registrados", font=("Arial", 22, "bold")).pack(
            side="left"
        )
        ctk.CTkButton(
            topo, text="Atualizar", width=90, command=self.atualizar_lista
        ).pack(side="right")
        self.lista = ctk.CTkScrollableFrame(lista_frame, fg_color="transparent")
        self.lista.pack(fill="both", expand=True, padx=12, pady=10)

    def adicionar_gasto(self):
        titulo = self.input_titulo.get().strip()
        valor_texto = self.input_valor.get().strip()
        descricao = self.input_descricao.get().strip()
        data_texto = self.input_data.get().strip()

        if not titulo:
            messagebox.showerror("Erro", "Digite o título do gasto.")
            return
        try:
            valor = Decimal(
                valor_texto.replace(".", "").replace(",", ".")
                if "," in valor_texto
                else valor_texto
            )
        except InvalidOperation:
            messagebox.showerror("Erro", "Digite um valor válido.")
            return
        try:
            data = datetime.strptime(data_texto, "%d/%m/%Y").date()
        except ValueError:
            messagebox.showerror("Erro", "Use a data no formato dd/mm/aaaa.")
            return
        try:
            self.registrar_gasto.executar(titulo, valor, descricao, data)
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        self.limpar_formulario()
        self.atualizar_lista()
        messagebox.showinfo("Sucesso", "Gasto registrado com sucesso!")

    def atualizar_lista(self):
        for widget in self.lista.winfo_children():
            widget.destroy()
        registros = self.exibir_gasto.executar()
        if not registros:
            ctk.CTkLabel(
                self.lista, text="Nenhum gasto registrado ainda.", font=("Arial", 14)
            ).pack(pady=40)
        for registro in reversed(registros):
            self.criar_item_gasto(registro)
        total = self.somar_gastos.executar_soma()
        self.label_total.configure(
            text=f"R$ {total:,.2f}".replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )

    def criar_item_gasto(self, registro):
        item = ctk.CTkFrame(self.lista, corner_radius=12)
        item.pack(fill="x", padx=3, pady=5)
        info = ctk.CTkFrame(item, fg_color="transparent")
        info.pack(side="left", fill="x", expand=True, padx=15, pady=10)
        ctk.CTkLabel(
            info, text=registro["titulo"], font=("Arial", 16, "bold"), anchor="w"
        ).pack(anchor="w")
        ctk.CTkLabel(info, text=registro.get("descricao", ""), anchor="w").pack(
            anchor="w", pady=(2, 0)
        )
        ctk.CTkLabel(
            info,
            text=f"{registro['data']}  •  ID: {registro['id'][:8]}",
            font=("Arial", 11),
            anchor="w",
        ).pack(anchor="w", pady=(3, 0))
        valor = Decimal(str(registro["valor"]))
        ctk.CTkLabel(
            item,
            text=f"R$ {valor:,.2f}".replace(",", "X")
            .replace(".", ",")
            .replace("X", "."),
            font=("Arial", 16, "bold"),
        ).pack(side="left", padx=10)
        ctk.CTkButton(
            item,
            text="Excluir",
            width=75,
            fg_color="#8B0000",
            hover_color="#B22222",
            command=lambda id_gasto=registro["id"]: self.excluir_gasto(id_gasto),
        ).pack(side="right", padx=10)

    def excluir_gasto(self, id_gasto):
        if not messagebox.askyesno("Confirmar exclusão", "Deseja excluir este gasto?"):
            return
        if self.delete_gasto.deletar_registro(id_gasto):
            self.atualizar_lista()
        else:
            messagebox.showerror("Erro", "Gasto não encontrado.")

    def limpar_formulario(self):
        for campo in (
            self.input_titulo,
            self.input_valor,
            self.input_descricao,
            self.input_data,
        ):
            campo.delete(0, "end")

    def executar(self):
        self.janela.mainloop()
