import pickle

class BinaryTreeNode():
    
    def __init__(self, key, value, left = None, right = None):
        self._key = key
        self._values = [value]
        self._left = None
        self._right = None
    
    def __len__(self):
        return len(self._values)
 

class BinaryTree():
    def __init__(self):
        self._root = None
        self._count = 0
        
    def __len__(self):
        return self._count
        
    def insert(self, key, value):
        y=None
        x=self._root
        while(x!=None):
            if(x._key==key):
                x._values.append(value)
                return
            y=x
            if(key<x._key):
                x=x._left
            else:
                x=x._right
        if(y==None):
            self._root=BinaryTreeNode(key,value)
        elif (key<y._key):
            y._left=BinaryTreeNode(key,value)
        else: 
            y._right=BinaryTreeNode(key,value)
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

