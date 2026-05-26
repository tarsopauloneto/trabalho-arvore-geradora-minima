import sys
import math

# Importando as classes do projeto (exigência do professor)
from uf import UF
from edge import Edge

def main():
    try:
        # Lê tudo de uma vez para processamento rápido
        input_data = sys.stdin.read().split()
        if not input_data:
            return
        
        iterator = iter(input_data)
        num_test_cases = int(next(iterator))
        
        for case_num in range(1, num_test_cases + 1):
            n = int(next(iterator))
            r = float(next(iterator))
            
            cities = []
            for _ in range(n):
                x = int(next(iterator))
                y = int(next(iterator))
                cities.append((x, y))
                
            # Criação das arestas usando a classe Edge do algs4
            edges = []
            for i in range(n):
                x1, y1 = cities[i]
                for j in range(i + 1, n):
                    x2, y2 = cities[j]
                    dist = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
                    edges.append(Edge(i, j, dist))
                    
            # A classe Edge já tem o método __lt__ que permite usar o sort() direto pelo peso
            edges.sort()
            
            uf = UF(n)
            states = n
            roads = 0.0
            railroads = 0.0
            
            # Lógica do Kruskal
            for edge in edges:
                u = edge.either()
                v = edge.other(u)
                dist = edge.weight
                
                # Se não forma ciclo, adicionamos à MST
                if not uf.connected(u, v):
                    uf.union(u, v)
                    
                    # Separação entre estradas e ferrovias
                    if dist <= r:
                        roads += dist
                        states -= 1
                    else:
                        railroads += dist
                        
            # Arredondamento matemático padrão (evitando o banker's rounding do Python)
            ans_roads = int(roads + 0.5)
            ans_railroads = int(railroads + 0.5)
            
            print(f"Case #{case_num}: {states} {ans_roads} {ans_railroads}")
            
    except StopIteration:
        pass
    except Exception:
        pass

if __name__ == '__main__':
    main()