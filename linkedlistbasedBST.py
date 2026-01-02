import time
import random

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None # left linked list link
        self.right = None # right linked list link

class BinarySearchTree:
    def __init__(self):
        self.root = None

    # 1 AND 2. INSERTION
    def insert(self,data):
        if self.root is None:
            self.root = TreeNode(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = TreeNode(data)
            else:
                self._insert_recursive(node.left, data)
        else:
            if node.right is None:
                node.right = TreeNode(data)
            else:
                self._insert_recursive(node.right, data)

    def get_height(self, node):
        """CALCULATES DEPTH OF TREE"""
        if node is None:
            return 0
        else:
            left_height = self.get_height(node.left)
            right_height = self.get_height(node.right)
            # SELECT THE DEEPEST SIDE AND ADD +1 FOR THE ROOT NODE
            return max(left_height, right_height) + 1

    #3. DELETE
    def delete(self,data):
        self.root = self._delete_recursive(self.root, data)

    def _delete_recursive(self, node, data):
        if node is None: return node

        if data < node.data:
            node.left = self._delete_recursive(node.left, data)
        elif data > node.data:
            node.rigth = self._delete_recursive(node.rigth, data)
        else:
            # single child or childless status
            if node.left is None: return node.right
            elif node.right is None: return node.left

            #Situation with two children: Find the smallest one in the bottom right tree
            temp = self._min_value_node(node.right)
            node.data = temp.data
            node.right = self._delete_recursive(node.right, temp.data)
        return node

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    #4. SEARCH
    def search(self,data):
        return self._search_recursive(self.root, data)

    def _search_recursive(self, node, data):
        if node is None or node.data == data:
            return node is not None
        if data < node.data:
            return self._search_recursive(node.left, data)
        return self._search_recursive(node.right, data)

    #5. TRAVERSAL
    def get_inorder(self, node, res):
        if node:
            self.get_inorder(node.left, res) #left
            res.append(str(node.data)) #node
            self.get_inorder(node.right, res) #right

    def get_preorder(self, node, res):
        if node:
            res.append(str(node.data)) #node
            self.get_preorder(node.left, res) #left
            self.get_preorder(node.right, res) #right

    def get_postorder(self, node, res):
        if node:
            self.get_postorder(node.left, res) #left
            self.get_postorder(node.right, res) #right
            res.append(str(node.data)) #node



bst = BinarySearchTree()
data_list = [25, 20, 36, 10, 22, 5, 12, 30, 40, 38]

#CALCULATE
start_time = time.perf_counter()

for d in data_list:
    bst.insert(d)

end_time = time.perf_counter()
# sn->ms
execution_time = (end_time - start_time) * 1000

#1000 NODES BST RANDOM
bst_1000 =BinarySearchTree()
data_1000 = random.sample(range(1, 10000),1000)

start_1000 = time.perf_counter()
for d in data_1000:
    bst_1000.insert(d)
end_1000 = time.perf_counter()
time_1000 = (end_1000 - start_1000) * 1000

# PERFORMANCE ANALYSOS
print("PERFORMANCE ANALYSIS")
print("FEATURE: 10 Node | 1000 Node")
print("TOTAL TIME (ms):", execution_time, "|", time_1000)
print("DEPTH:", bst.get_height(bst.root), "|", bst_1000.get_height(bst_1000.root))


print("Inorder traversal: ", end= " ")
res =[]; bst.get_inorder(bst.root, res); print(" - ".join(res))

print("Preorder traversal: ", end= " ")
res = []; bst.get_preorder(bst.root, res); print(" - ".join(res))

print("Postorder traversal: ", end= " ")
res = []; bst.get_postorder(bst.root, res); print(" - ".join(res))


