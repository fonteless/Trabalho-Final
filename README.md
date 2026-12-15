# Diario de Uso de IA

Esse e o mini CRUD que eu fiz pro Projeto 1. A ideia e registrar quando,
onde e pra que eu usei alguma ferramenta de IA em algum trabalho da
faculdade.

## O que o programa guarda

Cada registro tem:
- disciplina
- ferramenta de IA usada
- pra que foi usada (finalidade)
- data (formato DD-MM-AAAA)

Nenhum desses campos pode ficar vazio, e a data precisa ser valida.

## Como rodar

So precisa ter Python 3 instalado, nao usei nenhuma biblioteca de fora.

No terminal, dentro da pasta do projeto:
```
python3 diario_ia.py
```

Na primeira vez que roda, ele cria sozinho o arquivo `diario_ia.db`
(o banco de dados SQLite) do lado do script.

## O que da pra fazer no programa

1. Cadastrar um registro novo
2. Listar os registros que ja tem
3. Editar um registro (da pra deixar em branco pra nao mudar aquele campo)
4. Excluir um registro (pede confirmacao antes)
5. Sair

## Prints do programa rodando

<!-- colar aqui os prints de cada operacao: cadastrar, listar, editar e excluir -->

## Sobre o uso de IA

<!-- escrever aqui como eu usei IA nesse projeto, nas etapas de pesquisa,
codigo e README, e o que eu revisei/mudei depois -->

## Roteiro do video (ate 5 min)

1. Falar rapido qual problema eu escolhi e qual entidade o CRUD tem
2. Rodar o programa e mostrar as 4 operacoes funcionando
3. Mostrar o banco de dados sendo criado/alterado
4. Abrir o codigo e explicar um pedaco, tipo a funcao `data_valida` ou
   a funcao `editar`
5. Fechar falando sobre o uso de IA
