"""
Atividade Final - AED II - Rede Social
Ponto de partida em Python. Leia o README.md na raiz do repositório.

Carrega os dados e recebe os comandos do terminal.
"""
import aedlib  # biblioteca base do projeto (obrigatória - não remova)
from rede_social import RedeSocial


def social_main():
    """[SOCIAL-26] Carrega a rede e executa os comandos até SAIR ou fim de uma entrada."""
    usuarios, seguidores, posts = aedlib.social_carregar_dados()
    # usuarios:   [id, usuario, nome, data_cadastro]
    # seguidores: [seguidor, seguido]
    # posts:      [id, autor, data, curtidas, texto]

    print(f"Usuários carregados:  {len(usuarios)}")
    print(f"Conexões carregadas:  {len(seguidores)}")
    print(f"Posts carregados:     {len(posts)}")

    rede = RedeSocial(usuarios, seguidores, posts)
    print("Comandos disponíveis: BUSCAR @usuario, COMUNIDADES, SAIR")

    while True:
        try:
            partes = input("> ").split()
        except EOFError:
            break
        if not partes:
            continue

        comando = partes[0].upper()
        if comando == "SAIR" and len(partes) == 1:
            break

        if comando == "COMUNIDADES":
            if len(partes) != 1:
                print("Use COMUNIDADES sem argumentos.")
                continue

            tamanhos, isolados = rede.social_comunidades()
            print(f"Comunidades: {len(tamanhos)}")
            print("Tamanhos:", ", ".join(str(tamanho) for tamanho in tamanhos))
            print(f"Usuários isolados: {isolados}")
            continue

        if (
            comando != "BUSCAR"
            or len(partes) != 2
            or not partes[1].startswith("@")
            or len(partes[1]) == 1
        ):
            print("Use BUSCAR @usuario, COMUNIDADES ou SAIR.")
            continue

        perfil = rede.social_buscar_usuario(partes[1])
        if perfil is None:
            print(f"Usuário {partes[1]} não encontrado.")
            continue

        nome, data_cadastro, total_seguidos, total_seguidores, total_posts = perfil
        print(f"Nome: {nome}")
        print(f"Data de cadastro: {data_cadastro}")
        print(f"Seguidos: {total_seguidos}")
        print(f"Seguidores: {total_seguidores}")
        print(f"Posts: {total_posts}")


if __name__ == "__main__":
    social_main()
