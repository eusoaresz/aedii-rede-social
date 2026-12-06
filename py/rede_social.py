# padrão aedlib 2.6

from tabela_hash import TabelaDispersaSocial
from grafo import GrafoSocial

class RedeSocial:
    """[SOCIAL-26] Indexa usuários e mantém seus totais por ID."""

    def __init__(self, usuarios, seguidores, posts):
        """[SOCIAL-26] Monta o índice e os contadores com as linhas dos CSVs."""
        self._usuarios = TabelaDispersaSocial()
        ids_usuarios = [int(registro[0]) for registro in usuarios]
        maior_id = max(ids_usuarios, default=0)
        self._grafo = GrafoSocial(ids_usuarios)
        self._total_seguidos = [0] * (maior_id + 1)
        self._total_seguidores = [0] * (maior_id + 1)
        self._total_posts = [0] * (maior_id + 1)

        for id_usuario, usuario, nome, data_cadastro in usuarios:
            self._usuarios.social_inserir(
                usuario, (int(id_usuario), nome, data_cadastro)
            )

        for seguidor, seguido in seguidores:
            id_seguidor = int(seguidor)
            id_seguido = int(seguido)

            self._total_seguidos[id_seguidor] += 1
            self._total_seguidores[id_seguido] += 1
            self._grafo.social_adicionar_conexao(id_seguidor, id_seguido)

        for _, autor, _, _, _ in posts:
            self._total_posts[int(autor)] += 1

    def social_buscar_usuario(self, usuario):
        """[SOCIAL-26] Retorna nome, cadastro e totais do perfil, ou None."""
        registro = self._usuarios.social_buscar(usuario)
        if registro is None:
            return None

        id_usuario, nome, data_cadastro = registro
        return (
            nome,
            data_cadastro,
            self._total_seguidos[id_usuario],
            self._total_seguidores[id_usuario],
            self._total_posts[id_usuario],
        )

    def social_comunidades(self):
        """[SOCIAL-26] Retorna os tamanhos decrescentes e o total de isolados."""
        return self._grafo.social_comunidades()