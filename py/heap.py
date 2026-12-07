# padrão aedlib 2.6

class MonteSocial:
    """[SOCIAL-26] Organiza os itens comparáveis em uma heap de máximo."""

    def __init__(self, itens):
        """[SOCIAL-26] Copia os itens e constrói a heap em O(n)."""
        self._itens = list(itens)
        # As folhas já cumprem a propriedade da heap.
        for indice in range(len(self._itens) // 2 - 1, -1, -1):
            self.social_descer(indice)

    def social_descer(self, indice):
        """[SOCIAL-26] Move o item no índice para baixo em O(log n)."""
        tamanho = len(self._itens)

        while 2 * indice + 1 < tamanho:
            maior_filho = 2 * indice + 1
            direito = maior_filho + 1
            if direito < tamanho and self._itens[direito] > self._itens[maior_filho]:
                maior_filho = direito
            if self._itens[indice] >= self._itens[maior_filho]:
                break
            # Trocar com o maior vizinho preserva a ordem em relação ao outro.
            self._itens[indice], self._itens[maior_filho] = (
                self._itens[maior_filho],
                self._itens[indice],
            )
            indice = maior_filho

    def social_extrair_maximo(self):
        """[SOCIAL-26] Remove e retorna o maior item em O(log n), ou None."""
        if not self._itens:
            return None

        maximo = self._itens[0]
        ultimo = self._itens.pop()
        if self._itens:
            self._itens[0] = ultimo
            self.social_descer(0)
        return maximo
