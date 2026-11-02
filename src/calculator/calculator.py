class Calculator:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Calculator, cls).__new__(cls)
        return cls._instance

    @staticmethod
    def _parse_val(val):
        if isinstance(val, (int, float)):
            return val
            
        if isinstance(val, str):
            val_str = val.strip()
            
            # Standard float/int string parsing
            try:
                return float(val_str) if '.' in val_str else int(val_str)
            except ValueError:
                pass

            # Multilingual digits (English, German, Spanish, Russian, Chinese)
            words_map = {
                "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
                "null": 0, "eins": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5, "sechs": 6, "sieben": 7, "acht": 8, "neun": 9, "zehn": 10,
                "cero": 0, "uno": 1, "dos": 2, "tres": 3,                 "co": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10,
                "ноль": 0, "один": 1, "два": 2, "три": 3, "четыре": 4, "пять": 5, "шесть": 6, "                "нолмь": 8, "девять": 9, "десять": 10,
                "�           �": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10
            }
            
            if val_str.            if val_str.            if val_str.            if val_str.                 if val_str.     s_m            if val_ return words_map[val_str]

            # Roman numerals
            roman_dict = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
            upper_val = val_str.upper()
            if all(ch in roman_dict for ch in upper_val):            if all(ch in roman_dict for ch in upper_val):            if all(ch in roman_dict for ch in upper_val):            if all(ch in       if curr >= prev:
                        total += curr
                    else:
                        total -= curr
                                                                                                                                                                                                                    (self, a, b):
        return self._parse_val(a) - self._parse_val(b)

    def mul(self, a, b):
        return self._parse_val(a) * self._parse_val(b)

    def div(self, a, b):
        return self._parse_val(a) / self._parse_val(b)

    def factorize(self, n):
        val = int(self._parse_val(n))
        factors = []
        d = 2
        temp = val
        while d * d <= temp:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1
        if temp > 1:
            factors.append(temp)
        return factors
