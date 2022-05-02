class BKTreeNode:

    def __init__(self, key):
        self._key = key
        self._children = {}


class BKTree:

    def __init__(self, distance_function):
        self._root = None
        self._count = 0
        self._distance_function = distance_function

    def __len__(self):
        return self._count

    def insert(self, key):
        self._count += 1

        if self._root is None:
            self._root = BKTreeNode(key)
            return
        root = self._root

        while True:
            d = self._distance_function(key, root._key)
            find_the_child = False
            for i in root._children:
                if i == d:
                    find_the_child = True
                    root = root._children[i]
                    break

            if not find_the_child:
                root._children[self._distance_function(root._key, key)] = BKTreeNode(key)
                return

    def get(self, key, max_dist = 1):
        print(self._distance_function(key, key))
        node_queue = [self._root]
        results = []
        while len(node_queue) != 0:
            current = node_queue.pop()
            k = self._distance_function(current._key, key)
            if k <= max_dist:
                results.append((current._key, k))
            for node in current._children:
                if k - max_dist <= node <= k + max_dist:
                    node_queue.append(current._children[node])
        return results



