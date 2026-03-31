# Laboratório 6 — Construindo um Tokenizador BPE e Explorando o WordPiece

 **Instituição:** Instituto de Ensino Superior ICEV  
 **Disciplina:** Processamento de Linguagem Natural / Modelos de Linguagem  
 **Tag de entrega:** `v1.0`

## Descrição

Este laboratório implementa do zero o motor básico do algoritmo **Byte Pair Encoding (BPE)** e explora na prática o algoritmo **WordPiece** por meio do tokenizador multilíngue do BERT (Hugging Face). O objetivo é compreender como modelos Transformer convertem texto em tensores numéricos usando vocabulários de sub-palavras.

##  Estrutura do Projeto

```
lab6/
│
├── tarefa1_get_stats.py     # Tarefa 1 — Motor de Frequências
├── tarefa2_merge_vocab.py   # Tarefa 2 — Loop de Fusão (BPE)
├── tarefa3_wordpiece.py     # Tarefa 3 — WordPiece com BERT
├── requirements.txt         # Dependências do projeto
└── README.md                # Este arquivo
```

##  Instalação e Execução

### 1. Instale as dependências

```bash
py -m pip install -r requirements.txt
```

### 2. Execute cada tarefa individualmente

```bash
# Tarefa 1 — Motor de Frequências
py tarefa1_get_stats.py

# Tarefa 2 — Loop de Fusão
py tarefa2_merge_vocab.py

# Tarefa 3 — WordPiece com BERT
py tarefa3_wordpiece.py
```

## Tarefas

### Tarefa 1 — Motor de Frequências (`tarefa1_get_stats.py`)

Implementa a função `get_stats(vocab)` que recebe um dicionário de vocabulário (palavras separadas em caracteres + símbolo `</w>`) e retorna a frequência de cada par adjacente de símbolos.

**Validação:** o par `('e', 's')` deve retornar contagem **9** (6 de *newest* + 3 de *widest*).

### Tarefa 2 — Loop de Fusão (`tarefa2_merge_vocab.py`)

Implementa a função `merge_vocab(pair, v_in)` que substitui o par mais frequente pela versão fundida. Em seguida, um loop de **5 iterações** executa `get_stats` → `merge_vocab` sucessivamente, imprimindo o par fundido e o estado do vocabulário a cada rodada.

**Resultado esperado:** após as 5 iterações, o token morfológico `est</w>` emerge naturalmente no vocabulário.

### Tarefa 3 — WordPiece com BERT (`tarefa3_wordpiece.py`)

Carrega o tokenizador `bert-base-multilingual-cased` e aplica `.tokenize()` à frase:

 *"Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."*

**Saída real obtida (27 tokens):**

```
['Os', 'hip', '##er', '-', 'par', '##âm', '##etros', 'do', 'transform',
 '##er', 'são', 'in', '##cons', '##tit', '##uc', '##ional', '##mente',
 'di', '##f', '##í', '##cei', '##s', 'de', 'aj', '##usta', '##r', '.']
```

## O que significa o prefixo `##` nos tokens WordPiece?

Ao tokenizar palavras longas ou desconhecidas, o BERT as divide em **sub-palavras**. O prefixo `##` indica que aquele token é uma **continuação** (sufixo) do token anterior — ou seja, ele não inicia uma nova palavra.

**Exemplo real obtido na execução:**

```
"inconstitucionalmente"  →  ['in', '##cons', '##tit', '##uc', '##ional', '##mente']
"transformer"            →  ['transform', '##er']
"hiper"                  →  ['hip', '##er']
```

- `in` → início da palavra (sem prefixo `##`)
- `##cons`, `##tit`, `##uc`, `##ional` → fragmentos internos da palavra
- `##mente` → sufixo final

### Por que isso evita o problema de Out-Of-Vocabulary (OOV)?

Em tokenizadores tradicionais baseados em palavras inteiras, qualquer termo fora do vocabulário de treinamento gera um token `[UNK]` (desconhecido), travando a capacidade do modelo de lidar com aquela entrada. Com o WordPiece, **qualquer palavra pode ser decomposta em sub-palavras conhecidas** — no pior caso, até em caracteres individuais. Isso garante que o modelo nunca encontre um token verdadeiramente desconhecido, tornando-o robusto a neologismos, termos técnicos, palavras compostas e variações morfológicas.

## Declaração de Uso de IA Generativa

Partes deste código foram geradas com auxílio da ferramenta de IA generativa **Claude (Anthropic)**. Especificamente:

- A lógica de substituição de string com expressões regulares na função `merge_vocab` (Tarefa 2), utilizando `re.compile` com as âncoras `(?<!\S)` e `(?!\S)`, foi gerada por IA e posteriormente revisada e validada manualmente pelo aluno Gabriel Galvão Cardoso.
- A estrutura geral dos arquivos e os docstrings também contaram com apoio da IA e revisado por mim.

Toda a lógica foi compreendida, revisada e validada pelo autor antes da entrega, conforme exigido pelas diretrizes de integridade acadêmica do laboratório.