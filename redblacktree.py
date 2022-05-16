class RedBlackTreeNode():
    
    def __init__(self, key, value, parent = None, left = None, right = None):
        self._key = key
        self._values = [value]
        self._parent = parent
        self._black = False
        self._left = None
        self._right = None
    
    def __len__(self):
        return len(self._values)


class RedBlackTree():
    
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
            self._root=RedBlackTreeNode(key,value)
            self._root._black=True
        elif (key<y._key):
            y._left=RedBlackTreeNode(key,value)
            y._left._parent=y
            self._count += 1
            self.insertionfixup(y._left)
        else: 
            y._right=RedBlackTreeNode(key,value)
            y._right._parent=y
            self._count += 1
            self.insertionfixup(y._right)
        
        return
                            
    def _right_rotate(self, node):
        it = node._left                                       
        node._left = it._right                                
        if it._right != None :
            it._right._parent = node

        it._parent = node._parent                             
        if node._parent == None :                            
            self._root = it
            self._root._black=True
        elif node == node._parent._right :
            node._parent._right = it
        else :
            node._parent._left = it
        it._right = node
        node._parent = it
        return
        
    def _left_rotate(self, node):
        it = node._right                  
        node._right = it._left               
        if it._left != None :
            it._left._parent = node
        it._parent = node._parent   
        if node._parent == None :    
            self._root = it                                
        elif node == node._parent._left :
            node._parent._left = it
        else :
            node._parent._right = it
        it._left = node
        node._parent = it
        return
    
    def insertionfixup(self, k):
        while k._parent._black == False:
            
            if(k==None or k==self._root):
                if(k==None):
                    return
                self._root._black=True
                return
            
            if self._root==k._parent:
                self._root._black=True
                return
            
            if k._parent == k._parent._parent._right:  
                if k._parent._parent._left == None:
                    if k == k._parent._left:               
                        k = k._parent
                        self._right_rotate(k)                      
                    k._parent._black = True
                    k._parent._parent._black = False
                    self._left_rotate(k._parent._parent)
                else:
                    if k._parent._parent._left._black == False:                        
                        k._parent._parent._left._black = True                         
                        k._parent._black = True
                        k._parent._parent._black = False            
                        k = k._parent._parent  

                    else:
                        if k == k._parent._left:               
                            k = k._parent
                            self._right_rotate(k)                      
                        k._parent._black = True
                        k._parent._parent._black = False
                        self._left_rotate(k._parent._parent)
            else:  
                if k._parent._parent._right == None:
                    if k == k._parent._right:              
                        k = k._parent
                        self._left_rotate(k)                       
                    k._parent._black = True
                    k._parent._parent._black = False
                    self._right_rotate(k._parent._parent)
                else:
                    if k._parent._parent._right._black == False:                         
                        k._parent._parent._right._black = True                          
                        k._parent._black = True
                        k._parent._parent._black = False            
                        k = k._parent._parent   

                    else:

                        if k == k._parent._right:              
                            k = k._parent
                            self._left_rotate(k)                       
                        k._parent._black = True
                        k._parent._parent._black = False
                        self._right_rotate(k._parent._parent)
            if self._root == k:
                break
            if k._parent == None:
                break
            if k._parent._parent == None:
                break
                    
        self._root._black = True 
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