"""Parse the numeric slots in supported Korean and English report claims."""

import re
from decimal import Decimal


EN_DIGITS = "zero one two three four five six seven eight nine".split()
EN_SMALL = EN_DIGITS + "ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
EN_TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()
EN_VALUES = dict(zip(EN_SMALL, range(20))) | dict(zip(EN_TENS, range(20, 100, 10)))

EN_UNIT = "|".join(EN_DIGITS[1:])
EN_HYPHENS = "-‐‑–"
EN_LOW = rf"(?:{'|'.join(EN_SMALL[1:])}|(?:{'|'.join(EN_TENS)})(?:[ {re.escape(EN_HYPHENS)}](?:{EN_UNIT}))?)"
EN_GROUP = rf"(?:(?:{EN_UNIT}) hundred(?:(?: and)? {EN_LOW})?|{EN_LOW})"
EN_WORD = rf"(?a:zero|{EN_GROUP}(?: thousand(?:(?: and)? {EN_GROUP})?)?)"

KO_DIGITS = "영일이삼사오육칠팔구"
KO_VALUES = dict(zip(KO_DIGITS, range(10))) | {"공": 0}
KO_UNITS = {1: ("하나", "한"), 2: ("둘", "두"), 3: ("셋", "세"), 4: ("넷", "네"),
            5: ("다섯",), 6: ("여섯",), 7: ("일곱",), 8: ("여덟",), 9: ("아홉",)}
KO_TENS = dict(enumerate(("열", "스물", "서른", "마흔", "쉰", "예순", "일흔", "여든", "아흔"), 1))
KO_NATIVE = {word: value for value, words in KO_UNITS.items() for word in words} | {"스무": 20, "제로": 0}
KO_NATIVE.update({word: value * 10 for value, word in KO_TENS.items()})
KO_NATIVE.update({f"{ten}{one}": tens * 10 + ones for tens, ten in KO_TENS.items()
                  for ones, words in KO_UNITS.items() for one in words})
KO_ONE = "|".join(word for words in KO_UNITS.values() for word in words)
KO_NATIVE_WORD = rf"(?:{KO_ONE}|스무|제로|(?:{'|'.join(KO_TENS.values())})(?:\s*(?:{KO_ONE}))?)"
KO_PLACE_DIGITS = KO_DIGITS[1:]
KO_SINO = rf"(?=[{KO_PLACE_DIGITS}천백십])(?:[{KO_PLACE_DIGITS}]?천\s*)?(?:[{KO_PLACE_DIGITS}]?백\s*)?(?:[{KO_PLACE_DIGITS}]?십\s*)?[{KO_PLACE_DIGITS}]?"
KO_WORD = rf"(?:{KO_NATIVE_WORD}|[영공]|{KO_SINO})"

INTEGER_DIGITS = r"(?:[1-9][0-9]{0,2}(?:,[0-9]{3})+|[0-9]+)"
COUNT = rf"(?:{INTEGER_DIGITS}|{EN_WORD}|{KO_WORD})"
EN_DECIMAL = rf"(?a:{'|'.join(EN_DIGITS)})"
KO_DECIMAL = KO_DIGITS + "공"
EN_AMOUNT = rf"(?:[0-9]+|{EN_WORD})"
EN_FRACTION_PART = rf"(?:{EN_AMOUNT}|(?a:a))"
EN_SCALE = rf"(?a:(?:tenth|hundredth|thousandth|ten[{re.escape(EN_HYPHENS)}]thousandth)s?)"
EN_MIXED = r" (?:and|plus) "
KO_AMOUNT = rf"(?:[0-9]+|{KO_WORD})"
KO_SCALE = r"(?:십|백|천|만|10|100|1000|10000)"
KO_MIXED = r"\s*(?:과|와|더하기)\s*"
EN_FRACTION = rf"(?:{EN_AMOUNT}{EN_MIXED})?{EN_FRACTION_PART} {EN_SCALE}"
KO_FRACTION = rf"(?:{KO_AMOUNT}{KO_MIXED})?{KO_SCALE}\s*분의\s*{KO_AMOUNT}"
PERCENT_VALUE = (rf"(?:[0-9]+(?:\.[0-9]+)?|{EN_FRACTION}|{KO_FRACTION}|"
                 rf"{EN_WORD}(?: point (?:{EN_DECIMAL})(?: (?:{EN_DECIMAL}))*)?|"
                 rf"{KO_WORD}(?:\s*점\s*[{KO_DECIMAL}](?:\s*[{KO_DECIMAL}])*)?)")

EN_FRACTION_PARTS = re.compile(rf"(?P<numerator>{EN_FRACTION_PART}) (?P<unit>{EN_SCALE})")
EN_MIXED_PARTS = re.compile(rf"(?P<whole>{EN_AMOUNT}){EN_MIXED}{EN_FRACTION_PARTS.pattern}")
KO_FRACTION_PARTS = re.compile(
    rf"(?:(?P<whole>{KO_AMOUNT}){KO_MIXED})?(?P<unit>{KO_SCALE})\s*분의\s*(?P<numerator>{KO_AMOUNT})"
)
EN_PLACES = {"tenth": 1, "hundredth": 2, "thousandth": 3, "ten-thousandth": 4}
KO_PLACES = {"십": 1, "백": 2, "천": 3, "만": 4, "10": 1, "100": 2, "1000": 3, "10000": 4}


def integer(value):
    """Convert a count constrained by COUNT at its original claim position."""
    value = re.sub(rf"[{re.escape(EN_HYPHENS)}]", " ", value.strip().lower())
    if re.fullmatch(INTEGER_DIGITS, value):
        return int(value.replace(",", ""))
    if value.isascii():
        total = part = 0
        for word in value.split():
            if word == "hundred":
                part *= 100
            elif word == "thousand":
                total, part = part * 1_000, 0
            elif word != "and":
                part += EN_VALUES[word]
        return total + part
    value = value.replace(" ", "")
    if value in KO_NATIVE:
        return KO_NATIVE[value]
    if value in KO_VALUES:
        return KO_VALUES[value]
    places = {"천": 1_000, "백": 100, "십": 10}
    total = 0
    digit = None
    for char in value:
        if char in places:
            total += (digit if digit is not None else 1) * places[char]
            digit = None
        else:
            digit = KO_VALUES[char]
    return total + (digit or 0)


def fraction_decimal(match, english):
    fields = match.groupdict()
    whole = fields.get("whole")
    numerator = 1 if fields["numerator"] == "a" else integer(fields["numerator"])
    unit = fields["unit"]
    if english:
        if unit.endswith("s") != (numerator != 1):
            return None
        singular = re.sub(rf"[{re.escape(EN_HYPHENS)}]", "-", unit.removesuffix("s"))
        places = EN_PLACES[singular]
    else:
        places = KO_PLACES[unit]
    scale = 10 ** places
    if whole is not None and numerator >= scale:
        return None
    units, remainder = divmod(numerator, scale)
    units += integer(whole) if whole is not None else 0
    return Decimal(f"{units}.{remainder:0{places}d}")


def decimal(value):
    """Convert a percentage magnitude constrained by PERCENT_VALUE."""
    value = value.strip().lower()
    if value.isascii() and re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
        return Decimal(value)
    english = [m for pattern in (EN_FRACTION_PARTS, EN_MIXED_PARTS) if (m := pattern.fullmatch(value))]
    if english:
        # "one hundred and five hundredths" can mean 1.05 or 100.05.
        readings = {fraction_decimal(match, english=True) for match in english} - {None}
        return readings.pop() if len(readings) == 1 else None
    if korean := KO_FRACTION_PARTS.fullmatch(value):
        return fraction_decimal(korean, english=False)
    if " point " in value:
        whole, _, fractional = value.partition(" point ")
        digits = "".join(str(EN_VALUES[word]) for word in fractional.split())
    elif "점" in value:
        whole, _, fractional = value.partition("점")
        digits = "".join(str(KO_VALUES[char]) for char in fractional.replace(" ", ""))
    else:
        return Decimal(integer(value))
    return Decimal(f"{integer(whole)}.{digits}")
