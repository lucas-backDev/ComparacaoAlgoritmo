import tracemalloc
import os
import time
import random

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    print("Aviso: psutil não está instalado. Algumas métricas de memória não estarão disponíveis.")
    print("Para instalar: pip install psutil")

def heapify(arr, n, i):
    """
    Função para manter a propriedade do heap máximo
    """
    largest = i  # Inicializa o maior como raiz
    left = 2 * i + 1  # Filho esquerdo
    right = 2 * i + 2  # Filho direito
    
    # Se o filho esquerdo existe e é maior que a raiz
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    # Se o filho direito existe e é maior que o maior até agora
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    # Se o maior não é a raiz
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Troca
        # Recursivamente heapifica a subárvore afetada
        heapify(arr, n, largest)

def heapsort(arr):
    """
    Implementação do algoritmo HeapSort
    """
    n = len(arr)
    
    # Constrói um heap máximo
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extrai elementos do heap um por um
    for i in range(n - 1, 0, -1):
        # Move a raiz atual para o final
        arr[0], arr[i] = arr[i], arr[0]
        # Chama heapify na heap reduzida
        heapify(arr, i, 0)
    
    return arr

def carregar_dataset(arquivo):
    """
    Carrega números de um arquivo de dataset
    """
    print(f"[DEBUG] Tentando carregar arquivo: {arquivo}")
    print(f"[DEBUG] Caminho absoluto: {os.path.abspath(arquivo)}")
    print(f"[DEBUG] Arquivo existe: {os.path.exists(arquivo)}")
    
    try:
        with open(arquivo, 'r') as f:
            numeros = [int(linha.strip()) for linha in f if linha.strip()]
        print(f"[DEBUG] Carregados {len(numeros)} números do arquivo")
        print(f"[DEBUG] Primeiros 10 números: {numeros[:10]}")
        print(f"[DEBUG] Últimos 10 números: {numeros[-10:]}")
        return numeros
    except FileNotFoundError:
        print(f"Erro: Arquivo {arquivo} não encontrado!")
        print("[DEBUG] Tentando caminhos alternativos...")
        caminhos_alternativos = [
            arquivo.replace('datasets/', ''),
            f"./{arquivo}",
            arquivo.replace('datasets/', './'),
        ]
        
        for caminho_alt in caminhos_alternativos:
            print(f"[DEBUG] Testando: {caminho_alt}")
            if os.path.exists(caminho_alt):
                print(f"[DEBUG] Encontrado em: {caminho_alt}")
                try:
                    with open(caminho_alt, 'r') as f:
                        numeros = [int(linha.strip()) for linha in f if linha.strip()]
                    print(f"[DEBUG] Carregados {len(numeros)} números do arquivo alternativo")
                    return numeros
                except Exception as e:
                    print(f"[DEBUG] Erro ao ler arquivo alternativo: {e}")
        
        return []
    except ValueError as e:
        print(f"Erro ao converter números do arquivo {arquivo}: {e}")
        return []

def medir_memoria_heapsort(dados):
    """
    Mede o consumo de memória do HeapSort usando diferentes métodos
    """
    import sys
    
    # Limpa o tracemalloc antes de começar
    if tracemalloc.is_tracing():
        tracemalloc.stop()
    
    # Força garbage collection para limpeza
    import gc
    gc.collect()
    
    # Inicia tracemalloc
    tracemalloc.start()
    
    # Captura memória base (antes de copiar dados)
    memoria_base_atual, memoria_base_pico = tracemalloc.get_traced_memory()
    
    # Cria cópia dos dados (isso consome memória)
    dados_copia = dados.copy()
    
    # Captura memória após cópia
    memoria_pos_copia_atual, memoria_pos_copia_pico = tracemalloc.get_traced_memory()
    
    # Executa o algoritmo
    inicio_tempo = time.time()
    heapsort(dados_copia)
    fim_tempo = time.time()
    
    # Captura memória final
    memoria_final_atual, memoria_final_pico = tracemalloc.get_traced_memory()
    
    # Para o tracemalloc
    tracemalloc.stop()
    
    # Calcula consumos específicos
    memoria_copia = memoria_pos_copia_atual - memoria_base_atual
    memoria_algoritmo = memoria_final_pico - memoria_pos_copia_pico
    memoria_total = memoria_final_pico - memoria_base_pico
    
    # Estimativa teórica de memória dos dados
    tamanho_teorico = sys.getsizeof(dados) + sys.getsizeof(dados_copia)
    
    memoria_processo_mb = 0
    if PSUTIL_AVAILABLE:
        try:
            process = psutil.Process(os.getpid())
            memoria_processo_mb = process.memory_info().rss / 1024 / 1024  # MB
        except Exception as e:
            print(f"Erro ao obter memória do processo: {e}")
            memoria_processo_mb = 0
    
    return {
        'tempo_execucao': fim_tempo - inicio_tempo,
        'memoria_base': memoria_base_atual / 1024,  # KB
        'memoria_copia': memoria_copia / 1024,  # KB
        'memoria_algoritmo': memoria_algoritmo / 1024,  # KB
        'memoria_total': memoria_total / 1024,  # KB
        'memoria_pico_total': memoria_final_pico / 1024,  # KB
        'memoria_teorica': tamanho_teorico / 1024,  # KB
        'memoria_processo_mb': memoria_processo_mb,
        'tamanho_input': len(dados),
        'dados_ordenados': dados_copia
    }

def gerar_dados_teste(tamanho, tipo='aleatorio'):
    """
    Gera diferentes tipos de dados para teste
    """
    if tipo == 'aleatorio':
        return [random.randint(1, 10000) for _ in range(tamanho)]
    elif tipo == 'ordenado':
        return list(range(1, tamanho + 1))
    elif tipo == 'reverso':
        return list(range(tamanho, 0, -1))
    elif tipo == 'duplicados':
        return [random.randint(1, 100) for _ in range(tamanho)]

def testar_heapsort():
    """
    Função principal para testar o HeapSort com datasets específicos
    """
    print("=== TESTE DO ALGORITMO HEAPSORT ===\n")
    
    if not PSUTIL_AVAILABLE:
        print("NOTA: Executando sem psutil - algumas métricas de memória não estarão disponíveis.\n")
    
    print(f"[DEBUG] Diretório atual: {os.getcwd()}")
    print(f"[DEBUG] Arquivos no diretório atual: {os.listdir('.')}")
    if os.path.exists('datasets'):
        print(f"[DEBUG] Arquivos na pasta datasets: {os.listdir('datasets')}")
    else:
        print("[DEBUG] Pasta 'datasets' não existe")
    
    # Teste com datasets específicos dos arquivos
    print("\n--- TESTANDO COM DATASETS ESPECÍFICOS ---")
    datasets = [
        ('datasets/1000_numbers.txt', '1000 números'),
        ('datasets/5000_numbers.txt', '5000 números'),
        ('datasets/10000_numbers.txt', '10000 números')
    ]
    
    for arquivo, descricao in datasets:
        print(f"\n--- Testando {descricao} ---")
        dados = carregar_dataset(arquivo)
        
        if dados:
            print(f"[DEBUG] Amostra dos dados originais (primeiros 10): {dados[:10]}")
            print(f"[DEBUG] Dados estão ordenados originalmente? {dados == sorted(dados)}")
            
            resultado = medir_memoria_heapsort(dados)
            
            print(f"Dataset: {descricao}")
            print(f"  Elementos carregados: {len(dados)}")
            print(f"  Tempo: {resultado['tempo_execucao']:.6f}s")
            print(f"  Memória base: {resultado['memoria_base']:.2f} KB")
            print(f"  Memória para cópia: {resultado['memoria_copia']:.2f} KB")
            print(f"  Memória do algoritmo: {resultado['memoria_algoritmo']:.2f} KB")
            print(f"  Memória total usada: {resultado['memoria_total']:.2f} KB")
            print(f"  Memória pico: {resultado['memoria_pico_total']:.2f} KB")
            print(f"  Memória teórica: {resultado['memoria_teorica']:.2f} KB")
            
            if PSUTIL_AVAILABLE and resultado['memoria_processo_mb'] > 0:
                print(f"  Processo: {resultado['memoria_processo_mb']:.2f} MB")
            
            # Verifica se está ordenado corretamente
            esta_ordenado = all(resultado['dados_ordenados'][i] <= resultado['dados_ordenados'][i+1] 
                              for i in range(len(resultado['dados_ordenados'])-1))
            print(f"  Ordenação correta: {'✓' if esta_ordenado else '✗'}")
            
            # Mostra alguns valores para verificação
            print(f"  Primeiros 5 valores originais: {dados[:5]}")
            print(f"  Primeiros 5 valores ordenados: {resultado['dados_ordenados'][:5]}")
            print(f"  Últimos 5 valores ordenados: {resultado['dados_ordenados'][-5:]}")
        else:
            print(f"  Erro ao carregar dataset {arquivo}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    testar_heapsort()
