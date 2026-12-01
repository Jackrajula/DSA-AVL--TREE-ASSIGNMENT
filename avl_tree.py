class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        return self.get_height(node.left) - self.get_height(node.right) if node else 0

    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        # Perform rotation
        x.right = y
        y.left = T2

        # Update heights
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        # Perform rotation
        y.left = x
        x.right = T2

        # Update heights
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def insert(self, root, key):
        # 1. Standard BST insertion
        if not root:
            return Node(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root

        # 2. Update ancestor height
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        # 3. Check balance factor
        balance = self.get_balance(root)

        # Case 1: Left-Left (LL)
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # Case 2: Right-Right (RR)
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # Case 3: Left-Right (LR)
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Case 4: Right-Left (RL)
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def preorder(self, root):
        if not root:
            return []
        return [root.key] + self.preorder(root.left) + self.preorder(root.right)

    def inorder(self, root):
        if not root:
            return []
        return self.inorder(root.left) + [root.key] + self.inorder(root.right)


if __name__ == "__main__":
    avl = AVLTree()
    root = None

    # Initial elements
    elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]
    for el in elements:
        root = avl.insert(root, el)

    print("Before inserting 44:")
    print("Root:", root.key)
    print("Preorder:", avl.preorder(root))
    print("Inorder :", avl.inorder(root))

    # Insert element 44
    root = avl.insert(root, 44)

    print("\nAfter inserting 44 (RL Rotation applied):")
    print("New Root:", root.key)
    print("Preorder:", avl.preorder(root))
    print("Inorder :", avl.inorder(root))
