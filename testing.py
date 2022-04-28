import pickle
class BinaryTreeNode():
    
    def __init__(self, key, value, left = None, right = None):
        self._key = key
        self._values = [value]
        self._left = None
        self._right = None
 

class BinaryTree():
    def __init__(self):
        self._root = None
        self._count = 0
        
    def __len__(self):
        return self._count
        
    def insert(self, key, value):
        it= self._root
        if(self.get(key)!=None):
            self.get(key)._values.append(value)
            return
        else:
            while (1):
                if(self._root==None):
                    self._root=BinaryTreeNode(key,value)
                if(it._key>key and it._right!=None):
                    it = it._left
                    continue
                elif(it._key>key and it._left!=None):
                    it = it._left
                    continue
                elif(it._key<key and it._right==None):
                    it._right= BinaryTreeNode(key,value)
                    self._count+=1
                    break
                elif(it._key>key and it._left==None):
                    it._left=BinaryTreeNode(key,value)
                    self._count+=1
                    break
            return            
                      
    def get(self, key):
        it= self._root
        while (it!=None):
            if(it._key==key):
                return it
            elif(it._key<key):
                it=it._right
                continue
            elif(it._key>key):
                it = it._left
                continue
        return None

def test_binarytree():
    test_passed = True
    test_database = pickle.load( open( 'testdatabase.p', 'rb' ) )
    test_database = test_database['binarytree']

    keys = test_database['keys']
    result = test_database['result']

    BT = BinaryTree()
    for key in keys:
        BT.insert(key,None)

    nodes = []
    nodes.append(BT._root)
    nodes_checked = 0

    while len(nodes) > 0:
        node = nodes.pop()
        if not node is None:
            nodes_checked += 1
            nodes.append(node._left)
            nodes.append(node._right)
            target = result[node._key]
            if node._left is None:
                if not target['l'] is None:
                    test_passed = False
            else:
                if not node._left._key == target['l']:
                    test_passed = False
            if node._right is None:
                if not target['r'] is None:
                    test_passed = False
            else:
                if not node._right._key == target['r']:
                    test_passed = False

    BT = BinaryTree()
    BT.insert('1','a')
    BT.insert('1','b')
    BT.insert('1','c')

    if len(BT.get('1')) != 3:
        test_passed = False

    return test_passed

test_binarytree()