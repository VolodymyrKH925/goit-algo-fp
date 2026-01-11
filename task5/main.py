import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
  def __init__(self, key, color="white"):
    self.left = None
    self.right = None
    self.val = key
    self.color = color # Додатковий аргумент для зберігання кольору вузла
    self.id = str(uuid.uuid4()) # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val) # Використання id та збереження значення вузла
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


def draw_tree(tree_root, title=''):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)} # Використовуйте значення вузла для міток

    fig, ax = plt.subplots(figsize=(10, 7))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors, ax = ax)
    ax.set_title(title)
    plt.show()



def generate_gradient_colors(n):
    colors = []

    for i in range(n):
        intensity = int(255 * (i + 1) / n)
        hex_color = f"#{intensity:02x}{100:02x}{255 - intensity:02x}"
        colors.append(hex_color)
    return colors

def count_nodes(node):
    count = 0
    stack = [node]

    while stack:
        current = stack.pop()
        count += 1

        if current.left:
            stack.append(current.left)
        if current.right:
            stack.append(current.right)
    
    return count



def dfs_traversal_with_colors(root):
    stack = [root]

    color_index = 0
    colors = generate_gradient_colors(count_nodes(root))

    while stack:
        node = stack.pop()

        node.color = colors[color_index]
        color_index += 1

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    draw_tree(root, title="DFS - обхід дерева в глибину")



def bfs_traversal_with_colors(root):
    queue = deque([root])

    color_index = 0
    colors = generate_gradient_colors(count_nodes(root))

    while queue:
        node = queue.popleft()

        node.color = colors[color_index]
        color_index += 1

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    draw_tree(root, "BFS - обхід дерева в ширину")



# Тест
if __name__ == "__main__":
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    root.right.right = Node(20)

    root.left.left.left = Node(15)
    root.left.left.right = Node(55)
    root.left.right.left = Node(100)
    root.left.right.right = Node(130)
    root.right.left.left = Node(34)
    root.right.left.right = Node(23)
    root.right.right.left = Node(230)
    root.right.right.right = Node(420)



    dfs_traversal_with_colors(root)
    bfs_traversal_with_colors(root)