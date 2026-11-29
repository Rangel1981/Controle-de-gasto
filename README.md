# Controle de Gastos

Aplicação desktop em Python para registro, visualização, soma e exclusão de despesas pessoais, estruturada em camadas para manter o código organizado, desacoplado e fácil de evoluir.

## Funcionalidades

- Cadastro de novos gastos com título, valor, descrição e data
- Cálculo automático e exibição do total de gastos
- Listagem dos registros salvos com identificação única e exclusão de itens
- Suporte a interface gráfica (GUI) e fluxo por linha de comando/menu (`menu.py`, `gui.py`, `main.py`)
- Persistência de dados em arquivo JSON (`financeiro.json`)
- Preparação para empacotamento/execução local via script (`criar_executavel...`)

## Arquitetura do Projeto

O código foi organizado em camadas inspiradas em Clean Architecture, separando regras de negócio, casos de uso, persistência e interface:

```text
Controle-de-gasto/
├── registro_financeiro/
│   ├── application/      # Casos de uso (registrar_gasto.py, somar_gasto.py)
│   ├── domain/           # Entidades e regras centrais (entities.py)
│   ├── infrastructure/   # Persistência e acesso a dados (repository.py)
│   └── presentation/     # Interfaces de interação (menu.py, gui.py, main.py)
├── app.py
├── financeiro.json
├── requirements.txt
└── README.md
