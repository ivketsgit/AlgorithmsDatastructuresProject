class Ranker():

    def __init__(self,dataset,query_processor,binary_search_tree,bk_tree = None):
        self._dataset = dataset
        self._query_processor = query_processor
        self._binary_search_tree = binary_search_tree
        self._bk_tree = bk_tree

    def evaluate(self,query):
        """complete this function"""
        lijst_met_queries = self._query_processor.process(query)
        woordenboek_met_scores = {}
        for e in lijst_met_queries:
            kandidaten = []
            mogelijke_resultaten = self._binary_search_tree.get(e)
            kandidaten.extend(mogelijke_resultaten._values)
            if mogelijke_resultaten._values == None:
                a = self._bk_tree.get(e,2);
                for i in a._values:
                    b = self._binary_search_tree.get(i[0])
                    if b == None:
                        continue
                    for j in b._values:
                        if j not in kandidaten:
                                kandidaten.append(j)
            else:
                if len(mogelijke_resultaten._values) < 5:
                    a = self._bk_tree.get(e,2)
                    for i in a._values:
                        b = self._binary_search_tree.get(i[0])
                        if b == None:
                            continue
                        for j in b._values:
                            if j not in kandidaten:
                                kandidaten.append(j)
            for i in kandidaten:
                if i not in woordenboek_met_scores:
                    woordenboek_met_scores[i] = 1
                else:
                    woordenboek_met_scores[i] += 1
            res = []
            for i in sorted(woordenboek_met_scores.items(),key= lambda x:-x[1]):
                res.append(self._dataset.get_title(i[0]))
            
        return res