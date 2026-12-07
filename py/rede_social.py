# padrão aedlib 2.6

from tabela_hash import TabelaDispersaSocial
from grafo import GrafoSocial
from heap import MonteSocial
from avl import ArvoreAVLSocial

class RedeSocial:
    """[SOCIAL-26] Indexa usuários e mantém seus totais por ID."""

    def __init__(self, usuarios, seguidores, posts):
        """[SOCIAL-26] Monta o índice e os contadores com as linhas dos CSVs."""
        self._usuarios = TabelaDispersaSocial()
        ids_usuarios = [int(registro[0]) for registro in usuarios]
        maior_id = max(ids_usuarios, default=0)
        self._grafo = GrafoSocial(ids_usuarios)
        self._usuarios_por_id = [""] * (maior_id + 1)
        self._ids_usuarios = ids_usuarios
        self._total_seguidos = [0] * (maior_id + 1)
        self._total_seguidores = [0] * (maior_id + 1)
        self._total_posts = [0] * (maior_id + 1)
        self._posts = []
        self._posts_por_data = ArvoreAVLSocial()
        curtidas_por_usuario = [0] * (maior_id + 1)

        for id_usuario, usuario, nome, data_cadastro in usuarios:
            id_usuario = int(id_usuario)
            self._usuarios_por_id[id_usuario] = usuario
            self._usuarios.social_inserir(
                usuario, (id_usuario, nome, data_cadastro)
            )

        for seguidor, seguido in seguidores:
            id_seguidor = int(seguidor)
            id_seguido = int(seguido)

            self._total_seguidos[id_seguidor] += 1
            self._total_seguidores[id_seguido] += 1
            self._grafo.social_adicionar_conexao(id_seguidor, id_seguido)

        for id_post, autor, data, curtidas, texto in posts:
            id_autor = int(autor)
            total_curtidas = int(curtidas)
            self._total_posts[id_autor] += 1
            curtidas_por_usuario[id_autor] += total_curtidas
            post = (int(id_post), id_autor, data, total_curtidas, texto)
            self._posts.append(post)
            self._posts_por_data.social_inserir(data, post)

        self._ranking = [
            (
                2 * self._total_seguidores[id_usuario]
                + curtidas_por_usuario[id_usuario],
                self._usuarios_por_id[id_usuario],
            )
            for id_usuario in self._ids_usuarios
        ]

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

    def social_top_seguidos(self, k):
        """[SOCIAL-26] Retorna até k pares de @usuario e total de seguidores."""
        heap = MonteSocial(
            (self._total_seguidores[id_usuario], -id_usuario)
            for id_usuario in self._ids_usuarios
        )
        resultado = []
        for _ in range(min(k, len(self._ids_usuarios))):
            total, id_negativo = heap.social_extrair_maximo()
            resultado.append((self._usuarios_por_id[-id_negativo], total))
        return resultado

    def social_top_curtidos(self, k):
        """[SOCIAL-26] Retorna até k os posts com autor, data curtidas e texto"""
        heap = MonteSocial(
            (curtidas, -id_post, indice)
            for indice, (id_post, _, _, curtidas, _) in enumerate(self._posts)
        )

        resultado = []
        for _ in range(min(k, len(self._posts))):
            _, _, indice = heap.social_extrair_maximo()
            _, id_autor, data, curtidas, texto = self._posts[indice]
            resultado.append(
                (self._usuarios_por_id[id_autor], data, curtidas, texto)
            )
        return resultado

    def social_sugerir(self, usuario, k):
        """[SOCIAL-26] Retorna ate k sugestões, ou None se o usuário não existir"""
        registro = self._usuarios.social_buscar(usuario)
        if registro is None:
            return None

        id_usuario = registro[0]
        candidatos = self._grafo.social_candidatos(id_usuario)
        heap = MonteSocial(
            (pontuacao, -id_candidato)
            for id_candidato, pontuacao in candidatos
        )
        resultado = []
        for _ in range(min(k, len(candidatos))):
            pontuacao, id_negativo = heap.social_extrair_maximo()
            resultado.append((self._usuarios_por_id[-id_negativo], pontuacao))
        return resultado

    def social_ranking(self):
        """[SOCIAL-26] Retorna os pares de engajamento e usuário."""
        return self._ranking.copy()

    def social_posts_entre(self, inicio, fim):
        """[SOCIAL-26] Retorna autor, data, curtidas e texto no intervalo inclusivo."""
        return [
            (self._usuarios_por_id[id_autor], data, curtidas, texto)
            for _, id_autor, data, curtidas, texto
            in self._posts_por_data.social_buscar_intervalo(inicio, fim)
        ]
