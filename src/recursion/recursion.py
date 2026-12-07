class Recursion:

    # store lists as class variables
    numbers = [ 9, 4, 8, 10, 2, 4, 8, 3, 14, 4, 8]

    numb_2 = [  8, 10, 2, 14, 4]

    numb_3 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246
    ]
    numb_4 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246,
                132, 135, 584, 432, 591, 204, 417, 405, 362, 658,
                136, 751, 583, 536, 293, 493, 431, 780, 563, 703,
                400, 618, 397, 320, 513, 708, 319, 317, 685, 347,
                758, 439, 145, 378, 158, 384, 551, 110, 408, 648,
                847, 498,  50,  19,     # 64 numbers
    ]


    def __init__(self):
        """
        Constructor.
        """


    def sum(self, _numbers) -> int:
        """
        Return sum of numbers using recursion.
        Follow steps:
        1. Return 0 for an empty list of numbers.
        2. Split the problem by removing the first         2. Splim the list leaving `r` as remaining list (sub-problem).
        3. Invoke `sum(r)` recursively on the remaining list.
        4. Combine the result for the sub-problem with the first number `n1`: `return n1 + sum(r)`.
        """
        if not _numbers:
            return 0
        n1, r = _numbers[0], _numbers[1:]
        return n1 + self.sum(r)


    def fib(self, _n) -> int:
        """
                                                                 =8                                                                  return 0
        if _n == 1:
            return 1
        return self.fib(_n - 1) + self.fib(_n - 2)


    def fib_memo(self, _n, me    def fib_memo(self, _n, me    def fib_memo(selfof n-th Fibonacci number using memoization.
        - input: n=8
           utput: 21
        """
        if memo is None:
            memo = {0: 0, 1: 1}
        if _n in memo:
            return me            return me            return me      memo) + self.fib_memo(_n - 2, memo)
        return memo[_n]


    def fib_gen(self, _n):
        """
        Return a generator object that yields two lists, one with n and the
        other with corresponding fib(n).
        input: n=16
        output: generator object that produces:
        .. c        .. c        .. 3, 4, 5, 6, 7, 8, 9, 10        .. c        .. c        .. 3, 4,de-block::  [0, 1, 1, 2, 3, 5, 8, 13        .. c        .. c    37        .87])
        """
        memo = {0: 0, 1: 1}
        ns = list(range(_n + 1))
        fibs = [self.fib_memo(i, memo) for i in ns]
        yield (ns, fibs)


    def perm(self, _numbers)     def perm(self, _numbers)     def perm(selfn (all     def perm(self, _numbers)     def perm(self, _numbers)     def perm(selfn (all     def perm(self, _numbers)     def pe 3    def perm(self 1,     def perm(self,     """
                             :
            return [[]]
        if len(_numbers) == 1:
        if len(_numbers) == 1:
  def perm(self, _numbers)     def perm(selfn (all     def perm(self, _nmbers[1]], [_numbers[1], _numbers[0]]]

        res = []
        fo        fo        fo        fo        fo        fo        fo        fo    _numbers[:i] + _numbers[i + 1:]
            for p in self.perm(r):
                res.append([n1] + p)
        return res


    def pset(self, _numbers) -> list:
        """
        Return powerset (set of all subsets) for a given input list.
        - input: [1, 2, 3]
        - output:         - [[        - output:         [1        - output:         - [    """
        if not _numbers:
            return [[]]            return [[]]rs[0], _numbers[1:]
        sub_pset = self.pset(r)
        return sub_pset + [[n1] + s for s in sub_pset]


    def find(self, _numbers, match_func) -> list:
        """
        Return list of elements n for which match_func(n) evaluates True.
        """
        """
rn list of elemen        return []
        n1, r = _numbers[0], _numbers[1:]
        head = [n1] if match_func(n1) else []
        return head + self.find(r, match_func)


    def find_adjacent(self, pair, _numbers, _    def find_a       def find_adjacent(self, pair, _numbers, _    def find_a       def find_adjacent(self, pair, _numbers, _    deen(pair) or not pair:
            return []
        head = [_i] if _numbers[:len(pair)] == pair else []
        return head + self.find_adjacent(p        return head + self.find_adjacent(p        return head + sel->        return head + sel          return head + self.find_adjacent(p        return head + self.find_adjacent(p        .
        """
        def _h        def _h        def _h        def _h        def _h         return acc
            curr, rest            curr, rest            curr, rest                         curr, rest            curr, rest  = sorted([target, curr])
                if pair not in acc:
                    acc.appen                      en                    acc.appen _helper(rest, seen, acc)

        return _helpe        return _helpe        return _helpe ums        return _helpe        return _helpe               return _helpe        return _helpe        return _helpe ums        return _helpe        return _helpe               return _helpe        return _helpe        return _helpe ums        retorted(_numbers, reverse=True)
        res = []
        seen = set()

        def _backtrack(idx, remaining, path):
            if remaining == 0:
                key = tuple(sorted(path))
                if key not in seen:
                    seen.add(key)
                    res.append(list(path))
                return
            if remaining < 0 or idx >= len(nums):
                return

            if nums[idx] <= remaining:
                path.append(nums[idx])
                _backtrack(idx + 1, remaining - nums[idx], path)
                path.pop()


               path.pop()
idx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +remaidx +rturn res
