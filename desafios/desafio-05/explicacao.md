# Explicação — Desafio 05 — Gerenciador de Compras

**Aluno:** Eric Leal
**Data:** 29 de maio

---

## O que meu programa faz

_(Descreva em suas palavras o que cada parte do código faz.)_

---

## Resposta à Pergunta Obrigatória

> Por que usamos uma **lista** e não uma **tupla** para essa lista de compras? O que mudaria no comportamento do programa se tentássemos usar tupla?

Usamos uma lista porque ela é mutável, permitindo o uso do método .append() para adicionar elementos dinamicamente à medida que o usuário digita.

Se tentássemos usar uma tupla:

O programa sofreria um erro de execução (AttributeError), pois tuplas são imutáveis e não possuem o método .append().

Para adicionar itens, seríamos forçados a recriar uma nova tupla na memória a cada iteração (ex: tupla = tupla + (novo_item,)), o que é ineficiente e consome memória desnecessariamente.

---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
