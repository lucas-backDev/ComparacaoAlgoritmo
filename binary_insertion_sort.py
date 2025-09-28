import tracemalloc
import time
import random
import os
import sys

# Tentativa de importar psutil (opcional)
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    print("⚠️  psutil não está disponível. Algumas métricas de memória serão limitadas.")
    print("   Para instalar: pip install psutil")

def binary_search(arr, val, start, end):
    """Busca binária para encontrar a posição de inserção"""
    if start == end:
        return start if arr[start] > val else start + 1
    
    if start > end:
        return start
    
    mid = (start + end) // 2
    
    if arr[mid] < val:
        return binary_search(arr, val, mid + 1, end)
    elif arr[mid] > val:
        return binary_search(arr, val, start, mid - 1)
    else:
        return mid

def binary_insertion_sort(arr):
    """
    Implementação do Binary Insertion Sort
    Usa busca binária para encontrar a posição de inserção
    """
    if len(arr) <= 1:
        return arr
    
    for i in range(1, len(arr)):
        key = arr[i]
        # Encontra a posição usando busca binária
        pos = binary_search(arr, key, 0, i - 1)
        
        # Move elementos para a direita
        for j in range(i, pos, -1):
            arr[j] = arr[j - 1]
        
        # Insere o elemento na posição correta
        arr[pos] = key
    
    return arr

def medir_memoria_detalhada(algoritmo, dados, nome_teste):
    """Mede memória em diferentes etapas do processo"""
    print(f"\n🔍 Medindo memória para {nome_teste}...")
    
    # Limpa o tracemalloc e inicia nova medição
    if tracemalloc.is_tracing():
        tracemalloc.stop()
    
    # Medição da memória base
    tracemalloc.start()
    snapshot_base = tracemalloc.take_snapshot()
    memoria_base = sum(stat.size for stat in snapshot_base.statistics('lineno'))
    
    # Cria cópia dos dados
    dados_copia = dados.copy()
    snapshot_pos_copia = tracemalloc.take_snapshot()
    memoria_pos_copia = sum(stat.size for stat in snapshot_pos_copia.statistics('lineno'))
    
    # Executa o algoritmo
    inicio = time.perf_counter()
    resultado = algoritmo(dados_copia)
    fim = time.perf_counter()
    
    # Medição final
    snapshot_final = tracemalloc.take_snapshot()
    memoria_final = sum(stat.size for stat in snapshot_final.statistics('lineno'))
    
    # Estatísticas do tracemalloc
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    # Medição com psutil (se disponível)
    memoria_processo = None
    if PSUTIL_AVAILABLE:
        try:
            process = psutil.Process()
            memoria_processo = process.memory_info().rss / 1024 / 1024  # MB
        except:
            pass
    
    tempo_execucao = fim - inicio
    
    # Cálculos de consumo
    consumo_copia = memoria_pos_copia - memoria_base
    consumo_algoritmo = memoria_final - memoria_pos_copia
    consumo_total = memoria_final - memoria_base
    
    return {
        'tempo': tempo_execucao,
        'memoria_base': memoria_base,
        'memoria_pos_copia': memoria_pos_copia,
        'memoria_final': memoria_final,
        'consumo_copia': consumo_copia,
        'consumo_algoritmo': consumo_algoritmo,
        'consumo_total': consumo_total,
        'tracemalloc_current': current,
        'tracemalloc_peak': peak,
        'memoria_processo_mb': memoria_processo,
        'ordenado_corretamente': resultado == sorted(dados)
    }

def carregar_dataset(nome_arquivo):
    """Carrega dataset de um arquivo"""
    caminhos_possiveis = [
        f"datasets/{nome_arquivo}",
        nome_arquivo,
        f"./{nome_arquivo}",
        f"../datasets/{nome_arquivo}"
    ]
    
    print(f"🔍 Procurando arquivo: {nome_arquivo}")
    
    for caminho in caminhos_possiveis:
        print(f"   Tentando: {caminho}")
        if os.path.exists(caminho):
            print(f"   ✅ Encontrado em: {caminho}")
            try:
                with open(caminho, 'r') as f:
                    numeros = [int(linha.strip()) for linha in f if linha.strip()]
                print(f"   📊 Carregados {len(numeros)} números")
                print(f"   📝 Primeiros 5: {numeros[:5]}")
                print(f"   📝 Últimos 5: {numeros[-5:]}")
                return numeros
            except Exception as e:
                print(f"   ❌ Erro ao ler arquivo: {e}")
                continue
        else:
            print(f"   ❌ Não encontrado")
    
    print(f"❌ Arquivo {nome_arquivo} não encontrado em nenhum caminho!")
    return None

def testar_binary_insertion_sort():
    """Testa o Binary Insertion Sort apenas com datasets específicos"""
    print("=" * 80)
    print("🔄 TESTE DO BINARY INSERTION SORT")
    print("=" * 80)
    
    datasets = [
        ("1000_numbers.txt", "Dataset 1000 números"),
        ("5000_numbers.txt", "Dataset 5000 números"), 
        ("10000_numbers.txt", "Dataset 10000 números")
    ]
    
    print("\n📁 TESTANDO DATASETS ESPECÍFICOS:")
    print("-" * 50)
    
    for arquivo, descricao in datasets:
        print(f"\n🔸 {descricao}")
        dados = carregar_dataset(arquivo)
        
        if dados is not None:
            print(f"   📊 Tamanho: {len(dados)} elementos")
            print(f"   📈 Min: {min(dados)}, Max: {max(dados)}")
            
            resultado = medir_memoria_detalhada(binary_insertion_sort, dados, descricao)
            
            print(f"   ⏱️  Tempo: {resultado['tempo']:.6f}s")
            print(f"   🧠 Memória base: {resultado['memoria_base']:,} bytes")
            print(f"   📋 Consumo cópia: {resultado['consumo_copia']:,} bytes")
            print(f"   🔄 Consumo algoritmo: {resultado['consumo_algoritmo']:,} bytes")
            print(f"   📊 Consumo total: {resultado['consumo_total']:,} bytes")
            print(f"   📈 Peak memory: {resultado['tracemalloc_peak']:,} bytes")
            
            if resultado['memoria_processo_mb']:
                print(f"   💾 Memória processo: {resultado['memoria_processo_mb']:.2f} MB")
            
            print(f"   ✅ Ordenação correta: {resultado['ordenado_corretamente']}")
        else:
            print("   ❌ Não foi possível carregar o dataset")

if __name__ == "__main__":
    testar_binary_insertion_sort()
