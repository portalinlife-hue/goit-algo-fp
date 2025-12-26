import heapq  # Цей модуль реалізує бінарну купу

def dijkstra(graph, start):
    # Ініціалізація відстаней: до всіх вершин - нескінченність
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0  # Відстань до початкової точки = 0
    
    # Створюємо купу (чергу пріоритетів) і кладемо туди стартову вершину
    # Формат: (відстань, вершина)
    priority_queue = [(0, start)]
    
    while priority_queue:
        # Виймаємо вершину з найменшою відстанню (ось де працює купа!)
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        # Якщо ми знайшли коротший шлях раніше, пропускаємо цю ітерацію
        if current_distance > distances[current_vertex]:
            continue
        
        # Перевіряємо сусідів
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            
            # Якщо знайшли коротший шлях до сусіда - запам'ятовуємо його
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                # Додаємо оновленого сусіда в купу
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances

# Створимо граф (як словник словників)
# Вершини - це міста, значення - відстань між ними
graph_example = {
    'Київ': {'Житомир': 140, 'Полтава': 340, 'Одеса': 480},
    'Житомир': {'Київ': 140, 'Рівне': 190, 'Вінниця': 130},
    'Рівне': {'Житомир': 190, 'Львів': 210},
    'Львів': {'Рівне': 210, 'Тернопіль': 130},
    'Тернопіль': {'Львів': 130, 'Вінниця': 240, 'Хмельницький': 110},
    'Хмельницький': {'Тернопіль': 110, 'Вінниця': 120},
    'Вінниця': {'Житомир': 130, 'Хмельницький': 120, 'Тернопіль': 240, 'Київ': 270}, # Пряма дорога на Київ довша, ніж через Житомир? Перевіримо алгоритмом
    'Полтава': {'Київ': 340, 'Харків': 140},
    'Харків': {'Полтава': 140},
    'Одеса': {'Київ': 480, 'Умань': 270},
    'Умань': {'Одеса': 270, 'Вінниця': 160}
}

def main():
    start_city = 'Київ'
    print(f"Шукаємо найкоротші шляхи з міста: {start_city}")
    
    shortest_paths = dijkstra(graph_example, start_city)
    
    # Виводимо результати
    for city, distance in shortest_paths.items():
        if distance == float('infinity'):
            print(f"До міста {city} дістатися неможливо.")
        else:
            print(f"Відстань до {city}: {distance} км")

if __name__ == "__main__":
    main()