from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from view import show_books


def recomendar_livros(top_n=3, threshold=0.01):

    livros = show_books()

    print("Total de livros:", len(livros))

    if not livros or len(livros) < 2:
        return []

    titulos = []
    textos = []

    for livro in livros:

        titulo = str(livro[1])

        descricao = ""

        if len(livro) > 7 and livro[7]:
            descricao = str(livro[7])

        texto_completo = f"{titulo} {descricao}".lower()

        titulos.append(titulo)
        textos.append(texto_completo)

    print("TEXTOS:")
    for t in textos:
        print(t)

    # Vetorização
    tfidf = TfidfVectorizer(
        stop_words=None,
        ngram_range=(1, 2)
    )

    matriz = tfidf.fit_transform(textos)

    similaridade = cosine_similarity(matriz)

    print("MATRIZ:")
    print(similaridade)

    recomendacoes = []

    for i in range(len(titulos)):

        similares = list(enumerate(similaridade[i]))

        similares = [
            (idx, score)
            for idx, score in similares
            if idx != i and score > threshold
        ]

        similares.sort(
            key=lambda x: x[1],
            reverse=True
        )

        for idx, score in similares[:top_n]:

            recomendacoes.append({
                "livro": titulos[i],
                "recomendado": titulos[idx],
                "similaridade": round(score * 100, 2)
            })

    print("RECOMENDAÇÕES:")
    print(recomendacoes)

    return recomendacoes