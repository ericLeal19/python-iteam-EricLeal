# Projeto Integrador — Urna Eletrônica

O enunciado completo está no arquivo `projeto-integrador-urna.pdf` disponibilizado pelo professor.

## Estrutura esperada

Coloque seus arquivos `.py` nesta pasta. Recomendado:
- `urna_eletronica.py` — código principal
- `candidatos.py` — classes de candidatos (se usar módulos separados)
- `relatorio.py` — geração de relatório (se separado)

## Prazo

Entrega ao final da Aula 10, antes da prova final.


Respostas:

1. Como a herança ou dicionários facilitaram o cadastro de candidatos?
Optei por usar dicionários. Isso facilitou a lógica porque usei o número do candidato (e o ID do eleitor) como chave. Na hora da votação, não precisei criar um loop for para varrer uma lista inteira procurando a pessoa; a busca foi direta e instantânea (self.__candidatos.get(numero)), deixando o código bem mais limpo e eficiente.

2. Como você garantiu que o voto permanecesse anônimo e seguro?
Garanti o sigilo separando totalmente as ações: no momento do voto, eu apenas marco o objeto do eleitor como ja_votou = True e adiciono +1 ao objeto do candidato. Não criei nenhum registro que conecte quem votou em quem. Para a segurança, utilizei o encapsulamento com atributos privados (__votos e __ja_votou), o que impede que os votos sejam adulterados diretamente por fora da classe.

3. Qual foi o maior obstáculo técnico que você superou?
O maior desafio foi criar um fluxo de votação robusto que não "quebrasse" com entradas erradas, usando os blocos try/except. Dar o tratamento correto para quando o usuário digitava letras no lugar de números, ou inseria IDs que não existiam.