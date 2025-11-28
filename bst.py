import matplotlib.pyplot as plt

# Клас вузла дерева
class Node:
    def __init__(self, value):
        self.value = value      # Значення вузла
        self.left = None        # Лівий нащадок
        self.right = None       # Правий нащадок

# Клас бінарного дерева пошуку
class BinarySearchTree:
    def __init__(self):
        self.root = None        # Корінь дерева спочатку порожній

    # Метод для вставки нового значення
    def insert(self, value):
        if self.root is None:
            self.root = Node(value)  # Якщо дерево порожнє — створюємо корінь
        else:
            self._insert(self.root, value)  # Інакше вставляємо рекурсивно

    # Внутрішній рекурсивний метод вставки
    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)  # Вставляємо ліворуч
            else:
                self._insert(node.left, value)  # Рекурсивно йдемо ліворуч
        elif value > node.value:
            if node.right is None:
                node.right = Node(value)  # Вставляємо праворуч
            else:
                self._insert(node.right, value)  # Рекурсивно йдемо праворуч

    # Метод для друку елементів у порядку Inorder
    def print_inorder(self):
        self._print_inorder(self.root)
        print()  # Перехід на новий рядок після друку

    # Внутрішній рекурсивний метод друку
    def _print_inorder(self, node):
        if node:
            self._print_inorder(node.left)   # Спочатку ліве піддерево
            print(node.value, end=" ")       # Потім корінь
            self._print_inorder(node.right)  # Потім праве піддерево

    def draw(self):
        fig, ax = plt.subplots()
        ax.axis('off')  # Приховуємо осі
        self._draw_node(ax, self.root, 0, 0, 1.5)  # Рекурсивно малюємо дерево
        plt.show()

    # Внутрішній рекурсивний метод малювання вузла
    def _draw_node(self, ax, node, x, y, dx):
        if node:
            # Малюємо вузол
            ax.text(x, y, str(node.value), ha='center', va='center',
                    bbox=dict(facecolor='lightblue', edgecolor='black', boxstyle='circle'))
            # Малюємо ліве піддерево
            if node.left:
                ax.plot([x, x - dx], [y, y - 1], 'k-')  # З'єднувальна лінія
                self._draw_node(ax, node.left, x - dx, y - 1, dx / 1.5)
            # Малюємо праве піддерево
            if node.right:
                ax.plot([x, x + dx], [y, y - 1], 'k-')  # З'єднувальна лінія
                self._draw_node(ax, node.right, x + dx, y - 1, dx / 1.5)

tree = BinarySearchTree()

# Вставляємо кілька елементів
for n in [7, 3, 9, 1, 5, 8, 10]:
    tree.insert(n)

# Друкуємо дерево в порядку Inorder
tree.print_inorder()

# Графічно малюємо дерево
tree.draw()