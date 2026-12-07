# Relatório da Rede Social — AED II (TRABALHO FINAl)

## Testes de `BUSCAR` e `COMUNIDADES`

**Roger Soares**

### Terminal com os dados do projeto até aqui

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
