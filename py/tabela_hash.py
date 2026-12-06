# padrão aedlib 2.6

class TabelaDispersaSocial:
    """[SOCIAL-26] Encapsula os registros pelo @usuario com encadeamento"""

    def __init__(self, capacidade=4099):
        """[SOCIAL-26] Cria uma lista independente para cada compartimento"""
        if capacidade < 1:
            raise ValueError("A capacidade deve ser positiva.")
        self.compartimentos = [[] for _ in range(capacidade)]

    def social_indice(self, chave):
        """[SOCIAL-26] Calcula o índice do compartimento a partir da chave."""
        indice = 0
        capacidade = len(self.compartimentos)

        for caractere in chave:
            indice = (indice * 31 + ord(caractere)) % capacidade
        return indice

    def social_inserir(self, chave, registro):
        """[SOCIAL-26] Insere ou atualiza o registro referente a chave"""
        compartimento = self.compartimentos[self.social_indice(chave)]

        for posicao, (chave_existente, _) in enumerate(compartimento):
            if chave_existente == chave:
                compartimento[posicao] = (chave, registro)
                return
        compartimento.append((chave, registro))

    def social_buscar(self, chave):
        """[SOCIAL-26] Retorna o registro da chave ou None se ela não existir"""
        compartimento = self.compartimentos[self.social_indice(chave)]

        for chave_existente, registro in compartimento:
            if chave_existente == chave:
                return registro
        return None
