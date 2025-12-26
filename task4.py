import uuid
import networkx as nx
import matplotlib.pyplot as plt

# --- Клас та функції з умови завдання ---

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

# --- Наша нова логіка для Завдання 4 ---

def list_to_heap_tree(heap_list, index=0):
    """
    Рекурсивно перетворює список (масив купи) на дерево вузлів Node.
    """
    if index >= len(heap_list):
        return None
    
    # Створюємо вузол з поточного елемента
    node = Node(heap_list[index])
    
    # Рекурсивно створюємо лівого і правого нащадка
    # Формула для індексів у купі: лівий = 2*i + 1, правий = 2*i + 2
    left_index = 2 * index + 1
    right_index = 2 * index + 2
    
    node.left = list_to_heap_tree(heap_list, left_index)
    node.right = list_to_heap_tree(heap_list, right_index)
    
    return node

# Тестуємо
if __name__ == "__main__":
    # Приклад бінарної купи (Min-Heap, де батько менший за дітей)
    heap_array = [1, 3, 5, 7, 9, 2, 4, 3, 2]
    
    # Будуємо дерево
    heap_root = list_to_heap_tree(heap_array)
    
    # Малюємо
    print("Відображаю бінарну купу...")
    draw_tree(heap_root)