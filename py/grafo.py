# padrão aedlib 2.6

class GrafoSOcial:
    """[SOCIAL-26] Representa a ligação com listas de ajacência, com contadores de seguidores e seguidos por id."""

    def __init__(self, seguidores):
        """[SOCIAL-26] Prepara as listas para todos os IDs cadastrados."""
        self._ids_usuarios = ids_usuarios
        quantidade_indices = max(ids_usuarios, default=0) + 1
        self._seguidores = [[] for _ in range(quantidade_indices)]
        self._seguidores = [[] for _ in range(quantidade_indices)]

    def social_adicionar_conexao(self, seguidor, seguido):
        """[SOCIAL-26] Faz o registro de quem segue quem nas listas de adjacencia."""
        self._seguidos[seguidor].append(seguido)
        self._seguidores[seguido].append(seguidor)

    def social_comunidades(self):
        """[SOCIAL-26] Retorna os tamanhos das comunidades (componentes conexas) em ordem decrescente."""
        visitados = [False] * len(self._seguidos)
        frequencias = [0] * (len(self._ids_usuarios) + 1)

        for id_usuarios in self._ids_usuarios:
            if visitados[id_usuarios]:
                continue

            pilha = [id_usuarios]
            visitados[id_usuarios] = True
            tamanho = 0

            while pilha:
                atual = pilha.pop()
                tamanho += 1

                for vizinhos in (self._seguidos[atual], self._seguidores[atual]):
                    for vizinho in vizinhos:
                        if not visitados[vizinho]:
                            visitados[vizinho] = True
                            pilha.append(vizinho)

            frequencias[tamanho] += 1

        tamanhos = []
        for tamanho in range(len(self._ids_usuarios), 0, -1):
            for _ in range(frequencias[tamanho]):
                tamanhos.append(tamanho)

        isolados = frequencias[1]
        return tamanhos, isolados