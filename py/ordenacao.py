# padrão aedlib 2.6

class OrdenadorSocial:
    """[SOCIAL-26] Ordena pares de engajamento e usuário por Merge Sort."""

    def social_merge_sort(self, itens):
        """[SOCIAL-26] Ordena por engajamento decrescente e usuário crescente."""
        resultado = list(itens)
        auxiliar = resultado.copy()
        self.social_ordenar_intervalo(resultado, auxiliar, 0, len(resultado))
        return resultado

    def social_ordenar_intervalo(self, itens, auxiliar, inicio, fim):
        """[SOCIAL-26] Ordena recursivamente um intervalo semiaberto."""
        if fim - inicio < 2:
            return

        meio = (inicio + fim) // 2
        self.social_ordenar_intervalo(itens, auxiliar, inicio, meio)
        self.social_ordenar_intervalo(itens, auxiliar, meio, fim)
        self.social_intercalar(itens, auxiliar, inicio, meio, fim)

    def social_intercalar(self, itens, auxiliar, inicio, meio, fim):
        """[SOCIAL-26] Intercala escolhendo engajamento maior e @ menor."""
        for indice in range(inicio, fim):
            auxiliar[indice] = itens[indice]

        esquerda = inicio
        direita = meio
        destino = inicio

        while esquerda < meio and direita < fim:
            par_esquerdo = auxiliar[esquerda]
            par_direito = auxiliar[direita]
            if (
                par_esquerdo[0] > par_direito[0]
                or (
                    par_esquerdo[0] == par_direito[0]
                    and par_esquerdo[1] <= par_direito[1]
                )
            ):
                itens[destino] = par_esquerdo
                esquerda += 1
            else:
                itens[destino] = par_direito
                direita += 1
            destino += 1

        while esquerda < meio:
            itens[destino] = auxiliar[esquerda]
            esquerda += 1
            destino += 1

        while direita < fim:
            itens[destino] = auxiliar[direita]
            direita += 1
            destino += 1