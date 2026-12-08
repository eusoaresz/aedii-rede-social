# Relatório da Rede Social — AED II

**Roger Soares**

## Escopo e organização

As seis funcionalidades obrigatórias estão funcionando no terminal. O bônus da CLI por argumentos, com ajuda, saída JSON e códigos de saída para erros, ficou pendente, pois não tive muito tempo para integrar ele ao projeto(Deixei para a ultima hora infelizmente).

| Arquivo | Responsabilidade |
|---|---|
| `py/main.py` | Valida os comandos e exibe os resultados no terminal. |
| `py/aedlib.py` | Carrega os três arquivos CSV. |
| `py/rede_social.py` | Monta os índices, calcula os totais na carga e integra as consultas. |
| `py/tabela_hash.py` | Indexa usuários pelo `@usuario`. |
| `py/grafo.py` | Representa as conexões, encontra comunidades e pontua candidatos a sugestões. |
| `py/heap.py` | Implementa a heap de máximo usada pelos comandos `TOP` e por `SUGERIR`. |
| `py/ordenacao.py` | Implementa o Merge Sort do ranking. |
| `py/avl.py` | Indexa posts por data e consulta intervalos. |

## `BUSCAR` e `COMUNIDADES`

- **`BUSCAR`** foi usado uma hash polinomial com encadeamento. Os 4.099 compartimentos dão um fator de carga de cerca de 0,49 para os 2.000 usuários. A busca calcula o hash em `O(L)`, com `L` caracteres na chave, e compara até `B` chaves do compartimento. No pior caso, essas comparações custam `O(B × L)`. Os totais são calculados na carga e lidos por ID em `O(1)`.
- **`COMUNIDADES`** usa listas de seguidos e seguidores. A DFS iterativa percorre as duas listas para tratar as ligações nos dois sentidos. As frequências dos tamanhos permitem exibi-los em ordem decrescente. Na base fornecida, o custo é `O(V + E)`, com `V` usuários e `E` conexões.

### Testes no terminal

#### 07/12/2026

Execução a partir da raiz do repositório com `python py/main.py`. O programa carregou 2.000 usuários, 15.000 conexões e 20.000 posts.

| Entrada | Resultado esperado | Resultado observado |
|---|---|---|
| `COMUNIDADES` | 76 comunidades, 58 isolados e tamanhos em ordem decrescente | 76 comunidades e 58 isolados. As três maiores têm 930, 620 e 310 usuários. |
| `COMUNIDADES extra` | Mensagem de uso, pois o comando não recebe argumentos | `Use COMUNIDADES sem argumentos.` |
| `BUSCAR @henrique_nascimento`, na mesma sessão após consultar comunidades | Exibir o perfil e seus totais | Henrique Nascimento, cadastrado em 2022-10-26, com 10 seguidos, 12 seguidores e 8 posts. |
| `BUSCAR @inexistente` | Informar que o perfil não existe | `Usuário @inexistente não encontrado.` |
| `SAIR` | Encerrar a sessão interativa | A sessão foi encerrada. |

### Grafo pequeno no interpretador Python

| Entrada | Resultado esperado | Resultado observado |
|---|---|---|
| IDs `[1, 2, 3, 4]` e conexões `1 → 2` e `3 → 2` | `([3, 1], 1)` | O `assert` passou. A consulta agrupou os usuários 1, 2 e 3 e contou o usuário 4 como isolado. |
| Grafo com a lista de IDs vazia | `([], 0)` | O `assert` passou. A consulta retornou uma lista vazia de tamanhos e zero isolados. |

O primeiro caso verifica a travessia no sentido inverso da conexão entre 3 e 2. No interpretador, os dois testes voltaram ao prompt sem lançar `AssertionError`.

## `TOP_SEGUIDOS` e `TOP_CURTIDOS`

Os dois comandos estão implementados. A classe `MonteSocial`, em `py/heap.py`, usa uma heap de máximo para extrair primeiro os perfis com mais seguidores ou os posts com mais curtidas. Em caso de empate, o menor ID vem primeiro.

A construção da heap leva `O(n)` e cada extração leva `O(log n)`. O custo total é `O(n + m log n)`, em que `n` é o total de usuários ou posts, conforme o comando, e `m = min(k, n)`.

- `TOP_SEGUIDOS 3` retornou `@nicolas_mendes` (110), `@renata_pinto` (109) e `@mariana_costa` (109), nessa ordem.
- Com `k = 2500`, a consulta retornou os 2.000 usuários. No terminal, `TOP_SEGUIDOS 0` e `TOP_SEGUIDOS x` exibiram a mensagem de uso.
- `TOP_CURTIDOS 3` exibiu autor, data, curtidas e texto de três posts. Os autores e totais, em ordem, foram `@zeca_pinto` (2.988), `@ursula_martins` (1.274) e `@renata_souza2` (789).
- `TOP_CURTIDOS 0` exibiu a mensagem de uso. Na mesma sessão, `TOP_SEGUIDOS 3` retornou os resultados esperados.

## `SUGERIR`

O comando busca o usuário pela tabela hash e percorre dois passos no grafo dirigido. Cada perfil intermediário soma um ponto aos candidatos que segue. O próprio usuário e os perfis que ele já segue ficam de fora. A heap de máximo devolve até `k` candidatos por pontuação, com desempate pelo menor ID.

Após localizar o usuário, a consulta leva `O(V + A + m log C)` na base fornecida. Os vetores são inicializados por ID para `V` usuários, `A` é o total de conexões examinadas, `C` é o número de candidatos e `m = min(k, C)`. A extração só ocorre quando há candidatos.

- No teste com quatro perfis, Ana recebeu a `@dani` com 2 conexões em comum, mesmo com `k = 10`. Depois que Ana passou a seguir Dani, a lista ficou vazia.
- No terminal, `SUGERIR @henrique_nascimento 5` retornou cinco perfis, todos com 2 conexões em comum. `@mariana_gomes` não recebeu sugestões, `@inexistente` foi informado como usuário não encontrado e `k = 0` exibiu a mensagem de uso.

## `RANKING`

O engajamento é calculado como `2 × seguidores + soma das curtidas`. O Merge Sort foi escolhido por garantir `O(V log V)` mesmo no pior caso. A intercalação ordena pela maior pontuação e desempata pelo `@usuario` em ordem alfabética. O terminal exibe os 20 primeiros.

- `RANKING` mostrou `@zeca_pinto` (3.012), `@ursula_martins` (1.301) e `@renata_souza2` (939) nas três primeiras posições.
- No teste com `@bia` e `@ana` empatadas com 12 pontos e `@caio` com 20, a ordem obtida foi `@caio`, `@ana`, `@bia`.

## `POSTS_ENTRE`

A AVL guarda um nó por data e uma lista de posts por nó. O balanceamento mantém as inserções em `O(log D)`, com `D` datas distintas. Em uma lista ordenada, inserir uma nova data no meio pode exigir deslocamentos. A busca em ordem inclui as duas datas e pula os ramos fora do intervalo. A consulta custa `O(log D + P)`, com `P` posts retornados.

| Teste | Resultado observado |
|---|---|
| `POSTS_ENTRE 2026-09-05 2026-09-05` | 50 posts. |
| `POSTS_ENTRE 2024-01-01 2024-12-31` | 0 posts. |
| `POSTS_ENTRE 2026-09-06 2026-09-05` | Mensagem informando que a data inicial deve ser anterior ou igual à final. |
| `POSTS_ENTRE 2026-02-30 2026-03-01` | Mensagem de data inválida. |

As quatro rotações (LL, RR, LR e RL) passaram nos testes com três chaves. A árvore da base real manteve o balanceamento nas 669 datas distintas.
