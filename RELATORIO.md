# Relatório da Rede Social — AED II (TRABALHO FINAl)

## Testes de `BUSCAR` e `COMUNIDADES`

**Roger Soares**

### Terminal com os dados do projeto até aqui

#### 06/12/2026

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

## `TOP_SEGUIDOS`

`TOP_SEGUIDOS` está concluído e `TOP_CURTIDOS` está pendente. A classe `MonteSocial`, em `py/heap.py`, usa uma heap de máximo para extrair primeiro quem tem mais seguidores. Em caso de empate, o menor ID vem primeiro.

A construção da heap leva `O(n)` e cada extração leva `O(log n)`. O custo total é `O(n + m log n)`, com `n` usuários e `m = min(k, n)`.

- `TOP_SEGUIDOS 3` retornou `@nicolas_mendes` (110), `@renata_pinto` (109) e `@mariana_costa` (109), nessa ordem.
- Com `k = 2500`, a consulta retornou os 2.000 usuários. No terminal, `TOP_SEGUIDOS 0` e `TOP_SEGUIDOS x` exibiram a mensagem de uso.
