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
        if not _numbers:
            return 0
        n1, r = _numbers[0], _numbers[1:]
        return n1 + self.sum(r)


    def fib(self, _n) -> int:
        if _n <= 0:
            return 0
        if _n == 1:
            return 1
        return self.fib(_n - 1) + self.fib(_n - 2)


    def fib_memo(self, _n, memo=None) -> int:
        if memo is None:
            memo = {0: 0, 1: 1}
        if _n in memo:
            return memo[_n]
        memo[_n] = self.fib_memo(_n - 1, memo) + self.fib_memo(_n - 2, memo)
        return memo[_n]


    def fib_gen(self, _n):
        memo = {0: 0, 1: 1}
        ns = list(range(_n + 1))
        fibs = [self.fib_memo(i, memo) for i in ns]
        yield (ns, fibs)


    def perm(self, _numbers) -> list:
        if len(_numbers) == 0:
            return [[]]
        if len(_numbers) == 1:
            return [[_numbers[0]]]
        if len(_numbers) == 2:
            return [[_numbers[0], _numbers[1]], [_numbers[1], _numbers[0]]]

        res = []
        for i in range(len(_numbers)):
            n1 = _numbers[i]
            r = _numbers[:i] + _numbers[i + 1:]
            for p in self.perm(r):
                res.append([n1] + p)
        return res


    def pset(self, _numbers) -> list:
        if not _numbers:
            return [[]]
        n1, r = _numbers[0], _numbers[1:]
        sub_pset = self.pset(r)
        return sub_pset + [[n1] + s for s in sub_pset]


    def find(self, _numbers, match_func) -> list:
        if not _numbers:
            return []
        n1, r = _numbers[0], _numbers[1:]
        head = [n1] if match_func(n1) else []
        return head + self.find(r, match_func)


    def find_adjacent(self, pair, _numbers, _i=0) -> list:
        if len(_numbers) < len(pair) or not pair:
            return []
        head = [_i] if _numbers[:len(pair)] == pair else []
        return head + self.find_adjacent(pair, _numbers[1:], _i + 1)


    def find_pairs(self, n, _numbers) -> list:
        def _helper(nums, seen, acc):
            if not nums:
                return acc
            curr, rest = nums[0], nums[1:]
            target = n - curr
            if target in seen:
                pair = sorted([target, curr])
                if pair not in acc:
                    acc.append(pair)
            seen.add(curr)
            return _helper(rest, seen, acc)

        return _helper(_numbers, set(), [])


    def find_all_sums(self, n, _numbers) -> list:
        if n <= 0 or not _numbers:
            return []

        nums = sorted(_numbers, reverse=True)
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

            _backtrack(idx + 1, remaining, path)

        _backtrack(0, n, [])
        res.sort(key=lambda x: (len(x), sorted(x)))
        return res