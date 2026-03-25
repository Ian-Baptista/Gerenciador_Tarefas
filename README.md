# # 🗂️ Sistema de Gerenciamento de Tarefas (CLI)

Este projeto é um sistema de gerenciamento de tarefas desenvolvido em Python, executado via terminal (CLI). Ele permite ao usuário adicionar, listar, concluir e remover tarefas de forma simples e eficiente.

## 🚀 Funcionalidades

* ✅ Adicionar novas tarefas
* 📋 Listar todas as tarefas
* ✔️ Marcar tarefas como concluídas
* ❌ Remover tarefas
* 💾 Persistência de dados em arquivo JSON

## 🛠️ Tecnologias utilizadas

* Python 3
* Módulo `json` (para armazenamento de dados)

## 📂 Estrutura dos dados

As tarefas são armazenadas no arquivo `tarefas.json` no seguinte formato:

```json
[
    {
        "descricao": "Estudar Python",
        "concluida": false
    }
]
```

## ▶️ Como executar o projeto

1. Clone este repositório:

```bash
git clone https://github.com/Ian-Baptista/Gerenciador_tarefas.git
```

2. Acesse a pasta do projeto:

```bash
cd Gerenciador_tarefas
```

3. Execute o programa:

```bash
python sistemas_tarefas_terminal.py
```

## 💡 Aprendizados

Este projeto aborda conceitos importantes de programação em Python, como:

* Estruturas de repetição (`while`, `for`)
* Condicionais (`if`, `elif`, `else`)
* Estruturas de dados (listas e dicionários)
* Manipulação de arquivos
* Tratamento de erros (`try/except`)

## 📈 Possíveis melhorias

* 🔧 Edição de tarefas
* ⭐ Sistema de prioridade
* 📅 Data de vencimento
* 🖥️ Interface gráfica (Tkinter)
* 🌐 Transformação em API (Flask/FastAPI)

---

## 👨‍💻 Autor
Ian Araujo Baptista

Desenvolvido por [Seu Nome]
