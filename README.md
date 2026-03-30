# Projeto 1: Bug Tracker Minimalista 🐞

## 📌 Descrição
Este projeto é um sistema de gerenciamento de falhas (bugs) desenvolvido para a disciplina de desenvolvimento de sistemas. O objetivo é permitir que um analista de QA registre e visualize erros encontrados durante os testes.
Ao adicionar um bug e classificar conforme lista de "Severidade' note que para diferenciar a severidade adicionamos cores.

## 🏗️ Arquitetura do Projeto (3 Camadas)
O projeto foi estruturado seguindo o modelo de camadas para garantir a organização:

1.  **Front-end:** Desenvolvido em **Python com Streamlit**, focado em uma interface limpa e funcional para o usuário.
2.  **Back-end:** Lógica de processamento de dados e regras de negócio integradas via scripts Python.
3.  **Banco de Dados:** Utilização do **SQLite**, um banco de dados relacional que armazena as falhas de forma persistente em um arquivo local.

## 🛠️ Tecnologias Utilizadas
* Linguagem: Python 3.x
* Interface: Streamlit
* Banco de Dados: SQLite3
* Manipulação de Dados: Pandas

## 🚀 Como Rodar o Projeto
1. Certifique-se de ter o Python instalado.
2. Instale as dependências:
   ```bash
   pip install streamlit pandas

