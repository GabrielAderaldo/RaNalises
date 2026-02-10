# UNIDADE I – Modelar e representar problemas com grafos (14h)

> **Pergunta-chave:** Como representar problemas reais (rotas, redes sociais, agendas) em grafos de forma correta e computável?

---

## 🎯 Modelagem

### Resultados de Aprendizagem
Ao final da unidade, o estudante será capaz de:
*   Diferenciar tipos de grafos e escolher a representação adequada (matriz/lista).
*   Modelar um problema real simples em um grafo rotulado.
*   Justificar limitações e pressupostos do modelo escolhido, registrando o impacto da representação.

### Função no Processo Formativo
*   Habilita a leitura e criação de instâncias de grafos usadas nas unidades seguintes.
*   **Contexto:** Não faria sentido aplicar BFS/DFS ou otimização antes de consolidar a modelagem.
*   Consolida a base conceitual e notacional que será reutilizada em conectividade e otimização.

### Motivação e Contexto
Visualizar redes de transporte, amizade ou tarefas como mapas de pontos ligados ajuda a responder "quem alcança quem" ou "qual caminho seguir" antes de partir para algoritmos mais sofisticados.

---

## 📚 Conteúdo

*   **Fundamentos:** vértice, aresta, ordem, tamanho, densidade, grau; adjacência/incidência.
*   **Tipos de grafos:** simples, multigrafo, dirigido, ponderado, regular, completo, bipartido, planar, conexo, subgrafo, ciclo.
*   **Representações computacionais:** matrizes e listas de adjacência/incidência.

### Mapa Didático-Metodológico
*   **Conceito central:** Estrutura e semântica de grafos.
*   **Abordagem:** Exemplos visuais → Formalização → Pseudocódigo → Implementação baseada em `algs4` (Princeton).
*   **Técnicas:** Construção manual de grafos e uso das classes de suporte do repositório `algs4`.
*   **Ênfase didática:** Distinguir multigrafo vs. grafo simples; análise de custos de memória de cada estrutura.
*   **Conexão:** A escolha da representação impacta diretamente o desempenho dos algoritmos posteriores.

---

## 🚀 Práticas e Projeto

### Projeto da Unidade I
Análise de um tipo de grafo escolhido pela equipe, contemplando:
1.  Modelagem original do problema.
2.  Características principais e topologia.
3.  Cálculo de métricas: densidade, graus e vizinhanças.
4.  Representação computacional.

**Detalhes do Projeto:**
*   **Escopo mínimo:** Construção do grafo, cálculo de estatísticas básicas e produção de gráficos de densidade/distribuição de graus.
*   **Evidências:** Relatório com V, E, densidade, graus (médio/máximo/mínimo) e distribuição.
*   **Dataset:** Utilizar dados reais do repositório [SNAP (Stanford)](https://snap.stanford.edu/data/).

> **Delimitações Didáticas:**
> *   Não provar teoremas formais; foco em uso prático.
> *   Não antecipar algoritmos de busca ou otimização; foco apenas em modelagem e representação.

---

## 📅 Distribuição de Aulas

| Data | Dia | Tópico / Atividade |
| :--- | :--- | :--- |
| 02/02 | Seg | Apresentação da disciplina, material e regras. |
| 04/02 | Qua | Introdução a grafos + Prática "Pontes de Königsberg". |
| 09/02 | Seg | Tipos de grafos e Representação (Matriz/Lista). |
| 11/02 | Qua | Medidas estatísticas + **Checkpoint 1** (Modelagem inicial). |
| 16/02 | Seg | *Recesso - Carnaval* |
| 18/02 | Qua | *Recesso - Cinzas* |
| 23/02 | Seg | **Checkpoint 2** (Gráficos de densidade e distribuição). |
| 25/02 | Qua | **Checkpoint 3** (Relatório e preparação). |
| 02/03 | Seg | **Prova Teórica (AV1)** — 1ª Chamada. |
| 04/03 | Qua | **Apresentações do Trabalho** (10 min por equipe). |
| 09/03 | Seg | **Prova Teórica (AV1)** — 2ª Chamada. |

---

## ⚖️ Avaliações

*   **Formativas:** Checkpoints 1, 2 e 3; Quiz de identificação de grafos.
*   **Somativas (AV1 = P + T):**
    *   **Prova (40%):** Sem consulta.
    *   **Trabalho (60%):** Apresentação e relatório.

---

## 📖 Referências

### Material Didático
*   Conceitos Iniciais sobre Grafos.
*   Tipos de grafos e Representações computacionais.

### Bibliografia Principal
*   **SEDGEWICK & WAYNE.** *Algorithms*. Cap. 4 (4.1, 4.2).
*   **CORMEN et al.** *Algoritmos - Teoria e Prática*. Cap. 22 e 26.
*   **GOLDBARG & GOLDBARG.** *Grafos: conceitos, algoritmos e aplicações*. Cap. 1 e 5.
*   **NICOLETTI & HRUSCHKA.** *Fundamentos da teoria dos grafos*. Cap. 2, 3 e 5.
*   **NEWMAN.** *Networks*. Cap. 6.