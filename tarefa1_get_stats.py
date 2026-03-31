# ============================================================
# Laboratório 6 - P2: Tarefa 1 — O Motor de Frequências
# ============================================================

vocab = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}

def get_stats(vocab):
    """
    Varre o vocabulário e conta a frequência de cada par
    adjacente de símbolos/caracteres.

    Parâmetros:
        vocab (dict): dicionário {palavra_separada: frequência}

    Retorna:
        pairs (dict): dicionário {(símbolo_a, símbolo_b): contagem}
    """
    pairs = {}
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i + 1])
            pairs[pair] = pairs.get(pair, 0) + freq
    return pairs


if __name__ == "__main__":
    print("=" * 55)
    print("TAREFA 1 — Motor de Frequências")
    print("=" * 55)

    stats = get_stats(vocab)

    print("\nFrequências de todos os pares:\n")
    for pair, count in sorted(stats.items(), key=lambda x: -x[1]):
        print(f"  {pair}  →  {count}")

    par_es = stats.get(('e', 's'), 0)
    print(f"\n✔  Contagem do par ('e', 's'): {par_es}  (esperado: 9)")
    assert par_es == 9, "ERRO: contagem do par ('e','s') deveria ser 9!"
    print("✔  Validação aprovada!")
