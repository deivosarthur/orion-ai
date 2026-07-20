


from langchain_text_splitters import RecursiveCharacterTextSplitter


def dividir_documentos(documentos):
    """
    Divide los documentos en fragmentos más pequeños.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_documents(documentos)

    return chunks