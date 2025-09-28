# Análise de Performance de Algoritmos de Ordenação

Este projeto implementa e compara três algoritmos de ordenação (HeapSort, Binary Insertion Sort e Selection Sort) com medição precisa de tempo de execução e consumo de memória para análise acadêmica de performance.

## 📋 Visão Geral

O projeto foi desenvolvido para análise universitária comparativa de algoritmos de ordenação, demonstrando na prática as diferenças de complexidade temporal e espacial entre algoritmos O(n log n) e O(n²).

### Algoritmos Implementados

1. **HeapSort** - O(n log n)
2. **Binary Insertion Sort** - O(n²) 
3. **Selection Sort** - O(n²)

## 🏗️ Estrutura do Projeto

\`\`\`
├── heapsort.py                 # Implementação e teste do HeapSort
├── binary_insertion_sort.py    # Implementação e teste do Binary Insertion Sort
├── selection_sort.py           # Implementação e teste do Selection Sort
├── comparar_algoritmos.py      # Comparador unificado dos três algoritmos
├── datasets/                   # Datasets de teste
│   ├── 1000_numbers.txt       # 1.000 números para teste
│   ├── 5000_numbers.txt       # 5.000 números para teste
│   └── 10000_numbers.txt      # 10.000 números para teste
├── scripts/
│   └── executar_teste.py      # Script de execução automatizada
└── requirements.txt           # Dependências do projeto
\`\`\`

## 🔧 Instalação e Configuração

### Pré-requisitos
- Python 3.7+
- pip (gerenciador de pacotes Python)

**Nota**: O projeto funciona sem dependências externas. O `psutil` é opcional para medição avançada de memória.

## 🚀 Como Executar

### Teste Individual de Algoritmos
\`\`\`bash
# Testar apenas HeapSort
python heapsort.py

# Testar apenas Binary Insertion Sort
python binary_insertion_sort.py

# Testar apenas Selection Sort
python selection_sort.py
\`\`\`

### Comparação Completa
\`\`\`bash
# Comparar todos os algoritmos
python comparar_algoritmos.py
\`\`\`

### Teste Automatizado
\`\`\`bash
# Executar script de teste completo
python scripts/executar_teste.py
\`\`\`

## 📊 Algoritmos Detalhados

### 1. HeapSort (heapsort.py)

**Funcionamento:**
- Constrói um heap máximo a partir do array
- Extrai repetidamente o maior elemento (raiz) e reconstrói o heap
- Complexidade: O(n log n) em todos os casos

**Funções Principais:**
- `heapify(arr, n, i)`: Mantém propriedade do heap
- `heapsort(arr)`: Algoritmo principal de ordenação
- `medir_memoria_heapsort()`: Medição de performance

### 2. Binary Insertion Sort (binary_insertion_sort.py)

**Funcionamento:**
- Usa busca binária para encontrar posição de inserção (O(log n))
- Ainda precisa mover elementos para abrir espaço (O(n))
- Complexidade: O(n²) devido às movimentações

**Funções Principais:**
- `binary_search(arr, val, start, end)`: Busca binária otimizada
- `binary_insertion_sort(arr)`: Algoritmo principal
- `medir_memoria_binary_insertion()`: Medição de performance

### 3. Selection Sort (selection_sort.py)

**Funcionamento:**
- Encontra o menor elemento e o coloca na posição correta
- Número fixo de comparações independente da entrada
- Complexidade: O(n²) sempre

**Funções Principais:**
- `selection_sort(arr)`: Algoritmo principal
- `medir_memoria_selection()`: Medição de performance

### 4. Comparador (comparar_algoritmos.py)

**Funcionamento:**
- Executa os três algoritmos nos mesmos datasets
- Gera rankings por tempo e memória
- Valida correção da ordenação

## 📈 Metodologia de Medição

### Medição de Tempo
- Usa `time.perf_counter()` para precisão de nanossegundos
- Mede apenas o tempo de execução do algoritmo (sem I/O)

### Medição de Memória
- **Método Principal**: `tracemalloc` (built-in Python)
- **Método Alternativo**: `psutil` (opcional, mais detalhado)
- Mede em três etapas:
  1. Memória base (antes da cópia)
  2. Memória após cópia dos dados
  3. Memória após execução do algoritmo

### Datasets de Teste
- **1.000 números**: Teste básico de funcionalidade
- **5.000 números**: Teste intermediário
- **10.000 números**: Teste de escalabilidade

## 📊 Resultados Esperados

### Performance Temporal (Exemplo)
| Algoritmo | 1.000 elementos | 5.000 elementos | 10.000 elementos |
|-----------|----------------|-----------------|------------------|
| HeapSort | ~8ms | ~78ms | ~187ms |
| Binary Insertion Sort | ~352ms | ~9.308s | ~38.988s |
| Selection Sort | ~305ms | ~8.751s | ~32.886s |

### Consumo de Memória (Exemplo)
| Algoritmo | 1.000 elementos | 5.000 elementos | 10.000 elementos |
|-----------|----------------|-----------------|------------------|
| HeapSort | ~8.31 KB | ~39.75 KB | ~78.87 KB |
| Binary Insertion Sort | ~12.01 KB | ~43.60 KB | ~83.37 KB |
| Selection Sort | ~11.98 KB | ~43.56 KB | ~83.40 KB |

## 🔍 Interpretação dos Resultados

### Complexidade Temporal
- **HeapSort**: Crescimento logarítmico (O(n log n))
- **Algoritmos O(n²)**: Crescimento quadrático exponencial

### Escalabilidade
- **HeapSort**: Mantém performance aceitável em grandes datasets
- **Selection/Binary Insertion**: Tornam-se impraticáveis acima de 5.000 elementos

### Eficiência de Memória
- Todos têm complexidade espacial O(1) adicional
- Diferenças mínimas no consumo de memória
- HeapSort ligeiramente mais eficiente

## 🎯 Aplicações Práticas

### HeapSort
- Sistemas que requerem performance consistente
- Grandes volumes de dados
- Aplicações em tempo real

### Binary Insertion Sort
- Datasets pequenos (< 1.000 elementos)
- Quando o número de comparações é crítico
- Dados parcialmente ordenados

### Selection Sort
- Datasets muito pequenos
- Quando simplicidade é prioritária
- Sistemas com restrições de memória extremas

## 🐛 Troubleshooting

### Erro: ModuleNotFoundError: No module named 'psutil'
\`\`\`bash
# Instalar psutil (opcional)
pip install psutil

# Ou executar sem psutil (funcionalidade reduzida)
# O código detecta automaticamente e usa alternativa
\`\`\`

### Performance Muito Lenta
- Normal para algoritmos O(n²) com datasets grandes
- HeapSort deve ser rápido em todos os tamanhos
- Considere reduzir tamanho do dataset para testes iniciais

## 🤝 Contribuições

Este projeto foi desenvolvido para fins acadêmicos. Sugestões de melhorias na metodologia de medição ou otimizações nos algoritmos são bem-vindas.

## 📄 Licença

Projeto acadêmico de código aberto para análise de algoritmos de ordenação.
