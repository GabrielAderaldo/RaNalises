# Aqui vamos responder algumas perguntas importantes:

# Definição formal do grafo:
> Grafo: Um grafo é um par G = (V, E), em que V é um conjunto finito e E é um conjunto de subconjuntos de dois elementos de V. 
## Exemplo conceitual:
> Seja
> G = ({1, 2, 3, 4, 5, 6, 7}, {{1, 2}, {1, 3}, {2, 3}, {3, 4}, {5, 6}}).
> Aqui, V é o conjunto finito {1, 2, 3, 4, 5, 6, 7} e E é um conjunto que contém cinco sub- conjuntos de dois elementos de V: {1, 2}, {1, 3}, {2, 3}, {3, 4} e {5, 6}. Portanto, G = (V, E) é um grafo.

## Adjacência:
> Sejam G = (V, E) um grafo e u, ʋ Î V. Dizemos que u é adjacente a ʋ se e somente se {u, ʋ} Î E. A notação u ~ ʋ significa que u é adjacente a ʋ.

## Grau ou Valencia:
> Seja G = (V, E) e seja ʋ Î V. O grau de ʋ é o número de arestas com as quais ʋ é incidente. O grau (degree) de ʋ se denota por dG(ʋ) ou, se não houver risco de confusão,simplesmente por d(ʋ).

### Teorema:
> Seja G = (V, E). A soma dos graus dos vértices em G é o dobro do número de arestas; isto é,