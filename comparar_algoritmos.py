import tracemalloc
import time
import random
import os
from heapsort import heapsort, carregar_dataset as carregar_heap
from binary_insertion_sort import binary_insertion_sort, carregar_dataset as carregar_binary
from selection_sort import selection_sort, carregar_dataset as carregar_selection

def medir_algoritmo(algoritmo, dados, nome_algoritmo):
    """Mede tempo e memória de um algoritmo"""
    if tracemalloc.is_tracing():
        tracemalloc.stop()
    
    tracemalloc.start()
    dados_copia = dados.copy()
    
    inicio = time.perf_counter()
    resultado = algoritmo(dados_copia)
    fim = time.perf_counter()
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    return {
        'algoritmo': nome_algoritmo,
        'tempo': fim - inicio,
        'memoria_peak': peak,
        'correto': resultado == sorted(dados)
    }

def comparar_todos_algoritmos():
    """Compara os três algoritmos apenas com datasets específicos"""
    print("=" * 80)
    print("🏆 COMPARAÇÃO DOS TRÊS ALGORITMOS")
    print("=" * 80)
    
    algoritmos = [
        (heapsort, "HeapSort"),
        (binary_insertion_sort, "Binary Insertion Sort"),
        (selection_sort, "Selection Sort")
    ]
    
    datasets = [
        ("1000_numbers.txt", "1000 números"),
        ("5000_numbers.txt", "5000 números"),
        ("10000_numbers.txt", "10000 números")
    ]
    
    for arquivo, descricao in datasets:
        print(f"\n📊 DATASET: {descricao}")
        print("-" * 60)
        
        dados = carregar_heap(arquivo)  # Usa a função de qualquer um dos arquivos
        
        if dados is not None:
            resultados = []
            
            for algoritmo, nome in algoritmos:
                resultado = medir_algoritmo(algoritmo, dados, nome)
                resultados.append(resultado)
                
                print(f"🔸 {nome}:")
                print(f"   ⏱️  Tempo: {resultado['tempo']:.6f}s")
                print(f"   🧠 Memória: {resultado['memoria_peak']:,} bytes")
                print(f"   ✅ Correto: {resultado['correto']}")
            
            # Ranking por tempo
            resultados_tempo = sorted(resultados, key=lambda x: x['tempo'])
            print(f"\n🏃 Ranking por Tempo:")
            for i, r in enumerate(resultados_tempo, 1):
                print(f"   {i}º {r['algoritmo']}: {r['tempo']:.6f}s")
            
            # Ranking por memória
            resultados_memoria = sorted(resultados, key=lambda x: x['memoria_peak'])
            print(f"\n🧠 Ranking por Memória:")
            for i, r in enumerate(resultados_memoria, 1):
                print(f"   {i}º {r['algoritmo']}: {r['memoria_peak']:,} bytes")
        
        else:
            print("   ❌ Não foi possível carregar o dataset")

if __name__ == "__main__":
    comparar_todos_algoritmos()
