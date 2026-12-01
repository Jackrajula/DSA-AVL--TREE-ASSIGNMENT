# DSA_2 Assignment: AVL Tree Insertion & Rotation

## 1. Initial AVL Tree
**Elements inserted in order:** `40, 30, 50, 20, 60, 35, 45, 46, 41, 70`

All nodes maintain a Balance Factor (\(\text{BF} = \text{Height}_{\text{Left}} - \text{Height}_{\text{Right}}\)) within \(\{-1, 0, +1\}\), so no rotations are required during the initial construction:

```text
         40  (BF = -1)
       /    \
     30      50  (BF = 0)
    /  \    /  \
  20   35  45   60  (BF = -1)
          /  \    \
         41  46    70
```

---

## 2. Inserting Element `44`

1. **BST Placement:** `44` is inserted as the **right child of `41`**.
2. **Imbalance Detected:** Node **`40`** becomes unbalanced with \(\text{BF} = -2\), while its right child **`50`** has \(\text{BF} = +1\). This is a **Right-Left (RL) Case**.
3. **Double Rotation (RL Rotation):**
   - **Right Rotation on `50`:** `45` moves up, `50` becomes `45`'s right child, and `46` becomes `50`'s left child.
   - **Left Rotation on `40`:** `45` becomes the new root, `40` becomes `45`'s left child, and `41` (with `44`) attaches as `40`'s right child.

### Visual Diagram
![AVL Tree Diagram](avl_tree.png)

### Final Balanced AVL Tree
```text
           45  (BF = 0)
         /    \
       40      50  (BF = -1)
      /  \    /  \
    30   41  46   60  (BF = -1)
   /  \    \        \
  20  35   44       70
```

---

## 3. Code Implementation
See [`avl_tree.py`](avl_tree.py) for the complete Python implementation of the AVL tree and the insertion of element `44`.
