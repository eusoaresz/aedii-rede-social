# padrão aedlib 2.6

class GrafoSocial:
    """[SOCIAL-26] Representa a rede com listas de seguidos e seguidores por ID."""

    def __init__(self, ids_usuarios):
        """[SOCIAL-26] Inicializa as listas de adjacência por ID de usuário."""
        self._ids_usuarios = ids_usuarios
        quantidade_indices = max(ids_usuarios, default=0) + 1
        self._seguidos = [[] for _ in range(quantidade_indices)]
        self._seguidores = [[] for _ in range(quantidade_indices)]

    def social_adicionar_conexao(self, seguidor, seguido):
        """[SOCIAL-26] Registra que o usuário seguidor segue o usuário seguido."""
        self._seguidos[seguidor].append(seguido)
        self._seguidores[seguido].append(seguidor)

    def social_comunidades(self):
        """[SOCIAL-26] Retorna os tamanhos dos componentes e o total de isolados.
        Os tamanhos dos componentes vêm em ordem decrescente.
        """
        visitados = [False] * len(self._seguidos)
        frequencias = [0] * (len(self._ids_usuarios) + 1)

        # Começar pelos IDs cadastrados inclui usuários sem conexões.
        for id_usuarios in self._ids_usuarios:
            if visitados[id_usuarios]:
                continue

            pilha = [id_usuarios]
            visitados[id_usuarios] = True
            tamanho = 0

            while pilha:
                atual = pilha.pop()
                tamanho += 1

                # Para achar componentes, percorremos as conexões nos dois sentidos.
                for vizinhos in (self._seguidos[atual], self._seguidores[atual]):
                    for vizinho in vizinhos:
                        if not visitados[vizinho]:
                            # Marcar ao empilhar evita repetir o vizinho por outro caminho.
                            visitados[vizinho] = True
                            pilha.append(vizinho)

            frequencias[tamanho] += 1

        tamanhos = []
        # Ler as frequências do maior tamanho para o menor produz a ordem pedida.
        for tamanho in range(len(self._ids_usuarios), 0, -1):
            for _ in range(frequencias[tamanho]):
                tamanhos.append(tamanho)

        isolados = frequencias[1] if self._ids_usuarios else 0
        return tamanhos, isolados

    def social_candidatos(self, id_usuario):
        """[SOCIAL-26] Retorna pares de ID candidato e total de conexões que tem em comum."""
        seguidos_diretos = self._seguidos[id_usuario]
        excluidos = [False] * len(self._seguidos)
        pontuacoes = [0] * len(self._seguidos)
        candidatos = []

        excluidos[id_usuario] = True
        for seguido in seguidos_diretos:
            excluidos[seguido] = True

        # Cada perfil intermediário dá um ponto a quem ele segue.
        for intermediario in seguidos_diretos:
            for candidato in self._seguidos[intermediario]:
                if excluidos[candidato]:
                    continue
                if pontuacoes[candidato] == 0:
                    candidatos.append(candidato)
                pontuacoes[candidato] += 1

        return [(candidato, pontuacoes[candidato]) for candidato in candidatos]
