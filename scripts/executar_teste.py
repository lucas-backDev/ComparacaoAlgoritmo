import sys
import os

# Adiciona o diretório pai ao path para importar heapsort
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from heapsort import testar_heapsort, medir_memoria_heapsort, gerar_dados_teste

def teste_personalizado():
    """
    Permite testes personalizados com parâmetros específicos
    """
    print("=== TESTE PERSONALIZADO HEAPSORT ===\n")
    
    # Exemplo de teste com tamanho específico
    tamanho = int(input("Digite o tamanho do array (ex: 1000): ") or "1000")
    
    print(f"\nTipo de dados disponíveis:")
    print("1. Aleatório")
    print("2. Já ordenado")
    print("3. Ordem reversa")
    print("4. Com duplicados")
    
    escolha = input("Escolha o tipo (1-4): ") or "1"
    
    tipos = {'1': 'aleatorio', '2': 'ordenado', '3': 'reverso', '4': 'duplicados'}
    tipo_escolhido = tipos.get(escolha, 'aleatorio')
    
    print(f"\nExecutando HeapSort com {tamanho} elementos ({tipo_escolhido})...")
    
    dados = gerar_dados_teste(tamanho, tipo_escolhido)
    resultado = medir_memoria_heapsort(dados)
    
    print(f"\n--- RESULTADOS ---")
    print(f"Tamanho do input: {resultado['tamanho_input']}")
    print(f"Tempo de execução: {resultado['tempo_execucao']:.6f} segundos")
    print(f"Memória atual utilizada: {resultado['memoria_atual']:.2f} KB")
    print(f"Pico de memória: {resultado['memoria_pico']:.2f} KB")
    print(f"Memória do processo: {resultado['memoria_processo_mb']:.2f} MB")
    
    # Mostra uma amostra dos dados (primeiros e últimos 10)
    dados_ordenados = resultado['dados_ordenados']
    print(f"\nPrimeiros 10 elementos: {dados_ordenados[:10]}")
    print(f"Últimos 10 elementos: {dados_ordenados[-10:]}")
    
    # Verifica ordenação
    esta_ordenado = all(dados_ordenados[i] <= dados_ordenados[i+1] 
                       for i in range(len(dados_ordenados)-1))
    print(f"Ordenação correta: {'✓ SIM' if esta_ordenado else '✗ NÃO'}")

if __name__ == "__main__":
    print("Escolha o tipo de teste:")
    print("1. Teste automático (vários tamanhos)")
    print("2. Teste personalizado")
    
    opcao = input("Opção (1 ou 2): ") or "1"
    
    if opcao == "2":
        teste_personalizado()
    else:
        testar_heapsort()
