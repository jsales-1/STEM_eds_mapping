import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
import matplotlib.font_manager as fm
from scipy.ndimage import zoom
from PIL import Image
import pandas as pd
import numpy as np
from matplotlib.patches import Patch
import os
import re


def calculo_nm_por_pixel(
    path_imagem_com_barra_escala,
    escala_um,
    pixeis_imagem_escala_imagem_eletrons=[705, 2048],
    regiao_busca=(725, 735, 0, 300)
):
    """
    Calcula a resolução espacial de uma imagem de elétrons em nm/pixel
    utilizando a barra de escala de uma imagem de referência.

    Parâmetros
    ----------
    path_imagem_com_barra_escala : str
        Caminho da imagem que contém a barra de escala.

    escala_um : float
        Comprimento físico da barra de escala, em micrômetros (µm).

    pixeis_imagem_escala_imagem_eletrons : list ou tuple, opcional
        Larguras, em pixels, da imagem de referência e da imagem de elétrons,
        respectivamente. Padrão: [705, 2048].

    regiao_busca : tuple, opcional
        Região da imagem utilizada para localizar a barra de escala, definida
        por (y_inicio, y_fim, x_inicio, x_fim). Padrão: (725, 735, 0, 300).

    Retorno
    -------
    float
        Resolução espacial da imagem de elétrons, em nm/pixel.

    Observações
    -----------
    A detecção da barra considera pixels com intensidade inferior a 80.
    A função pressupõe que a barra esteja inteiramente contida na região
    de busca especificada.
    """

    img = Image.open(path_imagem_com_barra_escala).convert("L")
    imagem = np.array(img)

    # Recortar a região de busca da barra de escala
    y_inicio, y_fim, x_inicio, x_fim = regiao_busca
    regiao = imagem[y_inicio:y_fim, x_inicio:x_fim]

    # Encontrar a extensão horizontal da barra de escala
    pixels_escuros = regiao < 80
    contagem = pixels_escuros.sum(axis=0)

    x = np.where(contagem > 0)[0]

    x_inicio_barra = x.min()
    x_fim_barra = x.max()
    comprimento_px = x_fim_barra - x_inicio_barra

    # Calcular a relação entre as larguras das imagens
    relacao_imagem_escala_imagem_eletrons = (
        pixeis_imagem_escala_imagem_eletrons[0] /
        pixeis_imagem_escala_imagem_eletrons[1]
    )

    # Calcular a resolução espacial em nm/pixel
    nm_por_pixel = (
        escala_um * 1000 * relacao_imagem_escala_imagem_eletrons /
        comprimento_px
    )

    print(f"Relação imagem-escala-imagem elétrons: {relacao_imagem_escala_imagem_eletrons:.3f}")
    print(f"Início da barra: {x_inicio_barra} px")
    print(f"Fim da barra: {x_fim_barra} px")
    print(f"Comprimento: {comprimento_px} px")
    print(f"Escala: {nm_por_pixel:.3f} nm/pixel")

    return nm_por_pixel



def matrix_rgba(path_elemento, vetor_cor=[0, 0, 255, 255], eletrons_image_size= 2048):
    """
    Carrega uma matriz de dados de EDS, redimensiona suas dimensões e
    converte os valores em uma matriz de cores RGBA.

    Parâmetros
    ----------
    path_elemento : str
        Caminho do arquivo CSV contendo a matriz de intensidade do
        elemento obtida pelo mapeamento EDS.

    vetor_cor : list ou tuple, opcional
        Vetor RGBA utilizado para representar o elemento na imagem,
        com valores correspondentes a (R, G, B, A). Padrão: [0, 0, 255, 255],
        correspondente à cor azul com opacidade máxima.

    Retorno
    -------
    numpy.ndarray
        Matriz tridimensional de dimensões (eletrons_image_size, eletrons_image_size, 4), contendo
        os canais RGBA da imagem do elemento.

    Observações
    -----------
    A função remove a última coluna do arquivo CSV, que não faz parte
    da matriz de dados, e utiliza interpolação pelo método do vizinho
    mais próximo (order=0) para redimensionar a matriz para eletrons_image_size × eletrons_image_size
    pixels. Os valores de intensidade são multiplicados pelo vetor RGBA
    informado para gerar a representação colorida do elemento.
    """

    elemento = pd.read_csv(path_elemento, sep=",", header=None)
    coluna_vazia = len(elemento.columns)
    elemento = elemento.drop(columns=[coluna_vazia - 1])
    elemento = np.asarray(elemento)

    elemento = zoom(
        elemento,
        (eletrons_image_size / elemento.shape[0], eletrons_image_size / elemento.shape[1]),
        order=0
    )

    elemento_cor = np.zeros((*elemento.shape, 4), dtype=np.uint8)
    elemento_cor[:] = elemento[:, :, np.newaxis] * np.array(vetor_cor)

    return elemento_cor



def plotar_imagens(
    imagens,
    escala_nm,
    nm_por_pixel,
    formato=(2, 2),
    modo="matriz",
    sobrepor=False,
    legenda=None,
    salvar=None,
    diretorio="Imagens/Resultados",
    nome_arquivo="mapeamento",
    figsize=None,
    dpi=300,
    tema="claro",
    espacamento=(0.05, 0.15),
    ajustes=None
):
    """
    Plota imagens individualmente, em matriz ou sobrepostas, com barras de
    escala e opção de salvamento.

    Parâmetros
    ----------
    imagens : list
        Lista de tuplas no formato (imagem, cmap, titulo).
        Para sobreposição, as imagens são adicionadas na ordem da lista.

    escala_nm : float
        Comprimento físico da barra de escala, em nanômetros.

    nm_por_pixel : float
        Resolução espacial das imagens, em nanômetros por pixel.

    formato : tuple, opcional
        Número de linhas e colunas da matriz. Padrão: (2, 2).

    modo : str, opcional
        "matriz": apresenta as imagens em uma única matriz.
        "individual": apresenta cada imagem separadamente.
        Ignorado quando sobrepor=True.

    sobrepor : bool, opcional
        Se True, plota todas as imagens no mesmo eixo.

    legenda : list ou None, opcional
        Lista de elementos de legenda do Matplotlib, por exemplo:
        [Patch(facecolor="blue", label="Silício (Si)")].

    salvar : str ou None, opcional
        None: não salva.
        "individual": salva cada imagem separadamente.
        "matriz": salva a matriz completa.
        "ambos": salva as duas versões.
        Quando sobrepor=True, salva a figura sobreposta.

    diretorio : str, opcional
        Diretório onde os arquivos serão salvos.

    nome_arquivo : str, opcional
        Prefixo utilizado nos nomes dos arquivos.

    figsize : tuple ou None, opcional
        Dimensões da figura. Se None, utiliza (7 * colunas, 6 * linhas).

    dpi : int, opcional
        Resolução dos arquivos salvos. Padrão: 300.

    tema : str, opcional
        "claro": fundo branco, textos e bordas pretos.
        "escuro": fundo preto, textos e bordas brancos.

    espacamento : tuple, opcional
        Espaçamento horizontal e vertical entre os subplots (wspace, hspace).

    ajustes : dict ou None, opcional
        Ajustes das margens da figura utilizando left, right, bottom e top.

    Retorno
    -------
    None
    """

    if escala_nm <= 0 or nm_por_pixel <= 0:
        raise ValueError("A escala e nm_por_pixel devem ser positivos.")

    if modo not in ("matriz", "individual"):
        raise ValueError("modo deve ser 'matriz' ou 'individual'.")

    if salvar not in (None, "individual", "matriz", "ambos"):
        raise ValueError(
            "salvar deve ser None, 'individual', 'matriz' ou 'ambos'."
        )

    if tema == "escuro":
        cor_fundo = "black"
        cor_fundo_mapping = "black"
        cor_texto = "white"
        cor_borda = "white"
        cor_barra = "white"

    elif tema == "claro":
        cor_fundo = "white"
        cor_fundo_mapping = "black"
        cor_texto = "black"
        cor_borda = "black"
        cor_barra = "white"

    else:
        raise ValueError("tema deve ser 'claro' ou 'escuro'.")

    linhas, colunas = formato

    if linhas <= 0 or colunas <= 0:
        raise ValueError("O formato deve possuir linhas e colunas positivas.")

    if not sobrepor and len(imagens) > linhas * colunas:
        raise ValueError(
            "O formato não possui espaço suficiente para todas as imagens."
        )

    if sobrepor and salvar in ("individual", "ambos"):
        raise ValueError(
            "No modo sobreposto, utilize salvar='matriz' ou None."
        )

    if salvar is not None:
        os.makedirs(diretorio, exist_ok=True)

    comprimento_pixels = escala_nm / nm_por_pixel

    def adicionar_barra(ax):
        barra = AnchoredSizeBar(
            ax.transData,
            comprimento_pixels,
            f"{escala_nm:g} nm",
            loc="lower center",
            pad=0.5,
            color=cor_barra,
            frameon=False,
            size_vertical=3,
            fontproperties=fm.FontProperties(size=10)
        )

        ax.add_artist(barra)

    def configurar_eixo(ax, titulo):
        ax.set_facecolor(cor_fundo_mapping)
        ax.set_title(
            titulo,
            color=cor_texto,
            fontsize=13,
            pad=10
        )

        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_aspect("equal")

        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_color(cor_borda)
            spine.set_linewidth(1.2)

    def adicionar_imagem(ax, imagem, cmap, titulo):
        ax.set_facecolor(cor_fundo_mapping)
        ax.imshow(imagem, cmap=cmap)
        configurar_eixo(ax, titulo)
        adicionar_barra(ax)

    def criar_sobreposicao():
        tamanho = figsize if figsize is not None else (9, 7)

        fig, ax = plt.subplots(figsize=tamanho)
        fig.patch.set_facecolor(cor_fundo)

        for imagem, cmap, titulo in imagens:
            ax.imshow(imagem, cmap=cmap)

        titulo = "Sobreposição de imagens"
        configurar_eixo(ax, titulo)
        adicionar_barra(ax)

        if legenda is not None:
            ax.legend(
                handles=legenda,
                loc="upper right",
                facecolor=cor_fundo,
                labelcolor=cor_texto,
                edgecolor=cor_borda
            )

        if ajustes is not None:
            fig.subplots_adjust(**ajustes)
        else:
            fig.tight_layout()

        return fig

    def criar_matriz():
        tamanho = figsize if figsize is not None else (
            7 * colunas,
            6 * linhas
        )

        fig, axes = plt.subplots(
            linhas,
            colunas,
            figsize=tamanho,
            gridspec_kw={
                "wspace": espacamento[0],
                "hspace": espacamento[1]
            },
            squeeze=False
        )

        fig.patch.set_facecolor(cor_fundo)

        for ax, (imagem, cmap, titulo) in zip(axes.flatten(), imagens):
            adicionar_imagem(ax, imagem, cmap, titulo)

        for ax in axes.flatten()[len(imagens):]:
            ax.axis("off")
            ax.set_facecolor(cor_fundo_mapping)

        if ajustes is not None:
            fig.subplots_adjust(**ajustes)

        return fig

    def nome_seguro(titulo):
        return re.sub(r"[^\w-]", "_", titulo)

    def salvar_figura(fig, sufixo):
        caminho = os.path.join(
            diretorio,
            f"{nome_arquivo}_{sufixo}.png"
        )

        fig.savefig(
            caminho,
            dpi=dpi,
            bbox_inches="tight",
            facecolor=fig.get_facecolor()
        )

    def salvar_individual():
        for imagem, cmap, titulo in imagens:
            fig, ax = plt.subplots(figsize=(7, 6))

            fig.patch.set_facecolor(cor_fundo_mapping)
            adicionar_imagem(ax, imagem, cmap, titulo)

            if ajustes is not None:
                fig.subplots_adjust(**ajustes)
            else:
                fig.tight_layout()

            salvar_figura(fig, nome_seguro(titulo))
            plt.close(fig)

    if sobrepor:
        fig = criar_sobreposicao()

        if salvar is not None:
            salvar_figura(fig, "sobreposicao")

        plt.show()
        plt.close(fig)

        return

    if salvar in ("individual", "ambos"):
        salvar_individual()

    if modo == "individual":
        for imagem, cmap, titulo in imagens:
            fig, ax = plt.subplots(figsize=(7, 6))

            fig.patch.set_facecolor(cor_fundo)
            adicionar_imagem(ax, imagem, cmap, titulo)

            if ajustes is not None:
                fig.subplots_adjust(**ajustes)
            else:
                fig.tight_layout()

            plt.show()
            plt.close(fig)

    else:
        fig = criar_matriz()

        if salvar in ("matriz", "ambos"):
            salvar_figura(fig, "matriz")

        plt.show()
        plt.close(fig)

    if modo == "individual" and salvar in ("matriz", "ambos"):
        fig = criar_matriz()
        salvar_figura(fig, "matriz")
        plt.close(fig)
