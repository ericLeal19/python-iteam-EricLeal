# Explicação — Desafio 06 — Bio-Cadastro

**Aluno:** Eric Leal
**Data:** 29 de maio

---

## O que meu programa faz

_(Descreva em suas palavras o que cada parte do código faz.)_

---

## Resposta à Pergunta Obrigatória

> Por que usamos um **dicionário** para cada funcionário e não uma lista com dois itens como `["Ricardo", "Dev"]`? Qual é a desvantagem de `funcionario[0]` comparado a `funcionario["nome"]`?

Usamos um dicionário porque ele associa os dados a chaves nomeadas ("nome" e "cargo"), deixando claro o significado de cada valor, independentemente da ordem em que foram armazenados.

A principal desvantagem de usar índices numéricos como funcionario[0] em vez de chaves textuais como funcionario["nome"] é a perda de legibilidade e a fragilidade do código:

Legibilidade: Quem lê funcionario[0] precisa adivinhar ou lembrar o que a primeira posição armazena. Com funcionario["nome"], o código é autodocumentado.

Manutenibilidade: Se no futuro decidirmos adicionar um campo "ID" no início da estrutura, a lista viraria ["ID", "Ricardo", "Dev"]. Isso quebraria o programa inteiro, pois funcionario[0] passaria a retornar o ID, obrigando a alterar todos os índices do projeto. No dicionário, novas chaves não alteram o acesso às existentes.

---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
