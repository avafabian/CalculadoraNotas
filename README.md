# 📘 Sistema de Avaliação Escolar

Sistema simples desenvolvido em **Python** para calcular a média de alunos e determinar sua situação acadêmica com base em regras definidas pelo professor.

---

## 🎯 Objetivo do Projeto

Auxiliar professores no cálculo da média dos alunos, classificando-os como **Aprovado**, **Recuperação** ou **Reprovado**, a partir das notas informadas.

Este projeto foi desenvolvido com foco em **lógica de programação**, utilizando apenas conceitos básicos da linguagem Python.

---

## ⚙️ Funcionalidades

- Cadastro do nome do aluno
- Definição da média mínima para aprovação
- Definição da média mínima para recuperação
- Entrada de duas notas
- Validação das notas (entre 0 e 10)
- Cálculo da média final
- Classificação do aluno:
  - Aprovado
  - Recuperação
  - Reprovado
- Mensagens claras e personalizadas

---

## 🧠 Regras de Negócio

- As notas devem estar entre **0 e 10**
- A média final é calculada pela fórmula:

(nota1 + nota2) / 2

  - Classificação:
  - Média ≥ média de aprovação → **Aprovado**
  - Média ≥ média de recuperação e < média de aprovação → **Recuperação**
  - Média < média de recuperação → **Reprovado**

