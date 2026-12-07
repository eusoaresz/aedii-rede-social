# padrão aedlib 2.6


class NoArvoreSocial:
    """[SOCIAL-26] Agrupa os posts de uma data e guarda a altura do nó."""

    def __init__(self, data, post):
        """[SOCIAL-26] Cria uma folha com o primeiro post daquela data."""
        self.data = data
        self.posts = [post]
        self.esquerda = None
        self.direita = None
        self.altura = 1


class ArvoreAVLSocial:
    """[SOCIAL-26] Indexa posts por data ISO em uma árvore AVL."""

    def __init__(self):
        """[SOCIAL-26] Cria uma árvore vazia."""
        self._raiz = None

    def social_altura(self, no):
        """[SOCIAL-26] Retorna a altura armazenada, ou zero para ramo vazio."""
        return no.altura if no is not None else 0

    def social_atualizar_altura(self, no):
        """[SOCIAL-26] Recalcula a altura do nó em O(1) pelas alturas dos filhos."""
        no.altura = 1 + max(
            self.social_altura(no.esquerda), self.social_altura(no.direita)
        )

    def social_fator(self, no):
        """[SOCIAL-26] Retorna a diferença de altura entre esquerda e direita."""
        return self.social_altura(no.esquerda) - self.social_altura(no.direita)

    def social_rotacao_direita(self, no):
        """[SOCIAL-26] Promove o filho esquerdo e retorna a nova raiz do ramo."""
        nova_raiz = no.esquerda
        no.esquerda = nova_raiz.direita
        nova_raiz.direita = no
        # O nó rebaixado precisa ter a altura atualizada antes da nova raiz.
        self.social_atualizar_altura(no)
        self.social_atualizar_altura(nova_raiz)
        return nova_raiz

    def social_rotacao_esquerda(self, no):
        """[SOCIAL-26] Promove o filho direito e retorna a nova raiz do ramo."""
        nova_raiz = no.direita
        no.direita = nova_raiz.esquerda
        nova_raiz.esquerda = no
        self.social_atualizar_altura(no)
        self.social_atualizar_altura(nova_raiz)
        return nova_raiz

    def social_inserir(self, data, post):
        """[SOCIAL-26] Indexa um post pela data AAAA-MM-DD em O(log d)."""
        self._raiz = self.social_inserir_no(self._raiz, data, post)

    def social_inserir_no(self, no, data, post):
        """[SOCIAL-26] Insere o post e devolve a raiz balanceada do ramo."""
        if no is None:
            return NoArvoreSocial(data, post)
        if data == no.data:
            no.posts.append(post)
            return no
        if data < no.data:
            no.esquerda = self.social_inserir_no(no.esquerda, data, post)
        else:
            no.direita = self.social_inserir_no(no.direita, data, post)

        self.social_atualizar_altura(no)
        fator = self.social_fator(no)
        if fator > 1:
            # Caso LR: a rotação no filho transforma o ramo em um caso LL.
            if self.social_fator(no.esquerda) < 0:
                no.esquerda = self.social_rotacao_esquerda(no.esquerda)
            return self.social_rotacao_direita(no)
        if fator < -1:
            # Caso RL: a rotação no filho transforma o ramo em um caso RR.
            if self.social_fator(no.direita) > 0:
                no.direita = self.social_rotacao_direita(no.direita)
            return self.social_rotacao_esquerda(no)
        return no

    def social_buscar_intervalo(self, inicio, fim):
        """[SOCIAL-26] Retorna os posts do intervalo inclusivo em ordem de data."""
        resultado = []
        self.social_coletar_intervalo(self._raiz, inicio, fim, resultado)
        return resultado

    def social_coletar_intervalo(self, no, inicio, fim, resultado):
        """[SOCIAL-26] Coleta posts em ordem e poda ramos fora do intervalo."""
        if no is None:
            return
        # As datas à esquerda são menores e as da direita são maiores.
        if inicio < no.data:
            self.social_coletar_intervalo(no.esquerda, inicio, fim, resultado)
        if inicio <= no.data <= fim:
            resultado.extend(no.posts)
        if no.data < fim:
            self.social_coletar_intervalo(no.direita, inicio, fim, resultado)
