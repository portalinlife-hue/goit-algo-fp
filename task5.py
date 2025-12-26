import uuid
import networkx as nx
import matplotlib.pyplot as plt
import collections

class Node:
    def __init__(self, key, color="#000000"):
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

def draw_tree(tree_root, title):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

# --- Генерація градієнту кольорів ---
def generate_color(step, total_steps):
    """
    Генерує колір від темного (#1296F0) до світлого.
    Чим більший step, тим світліший колір.
    """
    base_r, base_g, base_b = 18, 150, 240 # #1296F0 - темно-блакитний
    
    # Змішуємо з білим (255, 255, 255) залежно від кроку
    factor = step / total_steps
    r = int(base_r + (255 - base_r) * factor)
    g = int(base_g + (255 - base_g) * factor)
    b = int(base_b + (255 - base_b) * factor)
    
    # Повертаємо HEX код
    return f'#{r:02x}{g:02x}{b:02x}'

# --- Обхід у глибину (DFS) ---
def dfs_visualize(root):
    if not root:
        return
    
    # Використовуємо стек (звичайний список у Python працює як стек)
    stack = [root]
    visited = []
    
    while stack:
        node = stack.pop() # Беремо останній доданий (LIFO)
        if node not in visited:
            visited.append(node)
            # Додаємо правий, потім лівий, щоб лівий оброблявся першим (бо стек перевертає)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    
    # Розфарбовуємо
    total_steps = len(visited)
    for i, node in enumerate(visited):
        node.color = generate_color(i, total_steps)
        
    draw_tree(root, "DFS (Обхід у глибину) - Від темного до світлого")

# --- Обхід у ширину (BFS) ---
def bfs_visualize(root):
    if not root:
        return
    
    # Використовуємо чергу (FIFO)
    queue = collections.deque([root])
    visited = []
    
    while queue:
        node = queue.popleft() # Беремо перший доданий
        if node not in visited:
            visited.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
                
    # Розфарбовуємо
    total_steps = len(visited)
    for i, node in enumerate(visited):
        node.color = generate_color(i, total_steps)
        
    draw_tree(root, "BFS (Обхід у ширину) - Від темного до світлого")

# --- Створення дерева для тесту ---
def build_sample_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root

if __name__ == "__main__":
    # Запуск DFS
    tree_dfs = build_sample_tree()
    print("Запускаю візуалізацію DFS...")
    dfs_visualize(tree_dfs)
    
    # Запуск BFS (створюємо нове дерево, щоб скинути кольори)
    tree_bfs = build_sample_tree()
    print("Запускаю візуалізацію BFS...")
    bfs_visualize(tree_bfs)