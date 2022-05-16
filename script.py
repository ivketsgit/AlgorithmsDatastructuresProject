from binarytree import BinaryTree
from bktree import BKTree
from redblacktree import RedBlackTree
from metrics import levenshtein_distance_DP
from metrics import levenshtein_distance_recursive
from ranker import Ranker
import project

query_processor =  project.QueryProcessor()
dataset = project.Dataset('Brooklyn_Public_Library_Catalog.csv', query_processor)
dataset.load()

keys = dataset.get_token_bookids()
RBT = RedBlackTree()
for key in keys:
    RBT.insert(key[0],key[1])
    
BKT = BKTree(levenshtein_distance_DP)
for key in dataset.get_dictionary():
    BKT.insert(key)
    
ranker = Ranker(dataset,query_processor, RBT, BKT)
results = ranker.evaluate('The search engine.')
print(results)