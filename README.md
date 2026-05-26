# Árvore Geradora Mínima

Projeto em Python que calcula uma árvore geradora mínima para conectar cidades com menor custo e classifica as conexões em estradas e ferrovias.

## Problema

- **Grupo:** G
- **Nome:** UVA 11228 - Transportation System
- **Link:** https://onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2169

## Integrantes do grupo

- Caio Pacely
- Catarina Garcia
- Paulo de Tarso Neto

## Linguagem utilizada

- Python 3

## Estrutura do repositório

```text
trabalho-arvore-geradora-minima/
├── README.md
├── src/
│   ├── main.py
│   └── módulos necessários para a solução
├── evidencias/
│   └── accepted.png
├── apresentacao/
│   └── apresentacao.pdf
└── dados/
    └── entradas_do_problema.txt
```

## Como executar

### Windows PowerShell

```powershell
Get-Content .\dados\entradas_do_problema.txt | py .\src\main.py
```

### Linux/macOS

```bash
python3 src/main.py < dados/entradas_do_problema.txt
```

## Modelagem do problema como grafo ponderado

Cada cidade é um vértice de um grafo completo, e o peso de cada aresta é a distância euclidiana entre duas cidades.

O objetivo do problema é conectar todas as cidades com o menor custo total. Por isso, o enunciado pode ser resolvido por uma árvore geradora mínima. Depois de obter a MST, cada aresta escolhida é classificada como:

- **estrada**, se a distância for menor ou igual a `r`;
- **ferrovia**, se a distância for maior que `r`.

O número de estados corresponde ao número de componentes conectados apenas por estradas dentro da MST.

## Algoritmo utilizado

Foi usada a estratégia de **Kruskal**:

1. gerar todas as arestas do grafo completo;
2. ordenar as arestas por peso crescente;
3. percorrer as arestas em ordem;
4. adicionar uma aresta apenas se ela não formar ciclo;
5. somar seu peso em estradas ou ferrovias conforme o limite `r`.

## Papel do Union-Find/DSU

O `UF` é usado para verificar se duas cidades já pertencem ao mesmo componente antes de inserir uma aresta na MST.

Assim, a estrutura evita ciclos e permite que o algoritmo de Kruskal monte a árvore geradora mínima corretamente.

## Papel da fila de prioridade ou escolha da próxima aresta

Não se aplica fila de prioridade nesta solução, porque a escolha da próxima aresta é feita por **ordenação prévia de todas as arestas**, seguindo a estratégia clássica de Kruskal.

## Variação de MST usada

A variação usada consiste em calcular a MST do grafo completo e, em seguida, separar as arestas selecionadas em dois grupos:

- arestas com peso `<= r`, que contam como estradas;
- arestas com peso `> r`, que contam como ferrovias.

Essa separação também determina o número final de estados.

## Análise de complexidade

Se `n` é o número de cidades:

- o número de arestas do grafo completo é `E = n * (n - 1) / 2`;
- a construção das arestas custa `O(n^2)`;
- a ordenação custa `O(E log E)`;
- as operações de `union` e `find` somadas custam `O(E * alpha(n))`.

Portanto, a complexidade total é dominada por `O(E log E)`, que neste problema equivale a `O(n^2 log n)`.

A memória é `O(E)`, pois todas as arestas são armazenadas antes da ordenação.

## Casos especiais relevantes

- Se todas as arestas escolhidas na MST tiverem peso `<= r`, existe apenas `1` estado e o custo de ferrovia será `0`.
- Se várias conexões exigirem distâncias `> r`, a MST ainda minimiza o custo total, mas o número de estados aumenta.
- O problema exige arredondamento para o inteiro mais próximo, por isso a solução soma `0.5` antes de converter para `int`.
- Para `n = 1`, a resposta deve ser `1 0 0` para o caso correspondente.

## Evidência de submissão Accepted

![Evidência de submissão Accepted](evidencias/accepted.png)
