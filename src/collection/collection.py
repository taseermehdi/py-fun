import itertools

class Collection:
    def contains(self, s, e):
        return s.count(e) if hasattr(s, 'count') else list(s).count(e)

    def zip(self, s, p):
        return list(zip(s, p))

    def pset(self, s):
        s_list = list(s)
        res = []
        for r in range(len(s_list) + 1):
            for comb in itertools.combinations(s_list, r):
                res.append(set(comb))
        return res

    def perm(self, p):
        return list(itertools.permutations(p))
