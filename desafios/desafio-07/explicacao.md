# Explicação — Desafio 07 — Bio-Calculadora

**Aluno:** _Eric Leal_
**Data:** _29 de maio_

---

## O que meu programa faz

_(Descreva em suas palavras o que cada parte do código faz.)_

---

## Resposta à Pergunta Obrigatória

> Por que separar as funções em um arquivo diferente do `solucao.py`? O que muda no projeto quando você tem 50 funções em vez de 3?

Separamos as funções para garantir a reutilização de código e a organização do projeto. O arquivo funcoes_mat.py funciona como uma biblioteca isolada, permitindo que outros scripts acessem os cálculos sem duplicação de lógica.

Quando o projeto cresce de 3 para 50 funções, mantê-las em um único arquivo gera:

Falta de legibilidade: O arquivo vira um "monolito" extenso e confuso para navegar e depurar.

Conflitos em equipe: Vários desenvolvedores mexendo no mesmo arquivo causam constantes conflitos de versão (merge conflicts no Git).

Solução: A modularização permite subdividir essas 50 funções em categorias menores e específicas (ex: geometria.py, estatistica.py).

---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
