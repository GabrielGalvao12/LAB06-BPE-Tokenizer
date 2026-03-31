# ============================================================
# Laboratório 6 - P2: Tarefa 2 — O Loop de Fusão
# ============================================================

import re
from tarefa1_get_stats import get_stats, vocab as vocab_inicial

def merge_vocab(pair, v_in):
    """Substitui todas as ocorrências isoladas do par de símbolos
    pela versão fundida (sem espaço entre eles).

    Parâmetros:
        pair  (tuple): par a fundir, ex.: ('e', 's')
        v_in  (dict) : vocabulário atual

    Retorna:
        v_out (dict): vocabulário atualizado após a fusão"""
    v_out = {}
    bigram = re.escape(' '.join(pair))
    pattern = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')

    for word, freq in v_in.items():
        new_word = pattern.sub(''.join(pair), word)
        v_out[new_word] = freq
    return v_out


if __name__ == "__main__":
    print("=" * 55)
    print("TAREFA 2 — Loop de Fusão (5 iterações)")
    print("=" * 55)

    # Copia o vocabulário inicial para não modificar o original
    vocab = dict(vocab_inicial)

    for i in range(1, 6):
        stats = get_stats(vocab)
        best_pair = max(stats, key=lambda p: stats[p])
        vocab = merge_vocab(best_pair, vocab)

        print(f"\n── Iteração {i} ──────────────────────────────────")
        print(f"  Par fundido : {best_pair}  (freq = {stats[best_pair]})")
        print(f"  Vocab atual :")
        for word, freq in vocab.items():
            print(f"    '{word}': {freq}")

    print("\n✔  Após 5 iterações, observe o token morfológico 'est</w>' formado!")
