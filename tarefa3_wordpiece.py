# ============================================================
# Laboratório 6 - P2: Tarefa 3 — Integração Industrial e WordPiece
# ============================================================

from transformers import AutoTokenizer

def carregar_tokenizador(model_name="bert-base-multilingual-cased"):
    """Carrega e retorna o tokenizador multilíngue do BERT.

    Parâmetros:
        model_name (str): nome do modelo no Hugging Face Hub

    Retorna:
        tokenizer: instância do AutoTokenizer"""
    print(f"Carregando tokenizador '{model_name}' …")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    print("✔  Tokenizador carregado com sucesso!\n")
    return tokenizer


def tokenizar_frase(tokenizer, frase):
    """Tokeniza uma frase usando o método .tokenize() do tokenizador.

    Parâmetros:
        tokenizer : instância do AutoTokenizer
        frase (str): texto a ser segmentado

    Retorna:
        tokens (list): lista de tokens WordPiece"""
    return tokenizer.tokenize(frase)


if __name__ == "__main__":
    print("=" * 55)
    print("TAREFA 3 — WordPiece com BERT Multilíngue")
    print("=" * 55)

    tokenizer = carregar_tokenizador()

    frase = (
        "Os hiper-parâmetros do transformer são "
        "inconstitucionalmente difíceis de ajustar."
    )

    tokens = tokenizar_frase(tokenizer, frase)

    print(f"Frase original:\n  {frase}\n")
    print(f"Tokens WordPiece gerados ({len(tokens)} tokens):")
    print(f"  {tokens}")
