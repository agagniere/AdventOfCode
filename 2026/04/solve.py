from sys import stdin
from itertools import batched

def isPatternSizeValid(barcode, size) -> bool:
    pattern = list(barcode[:size])
    for chunk in batched(barcode[size:], size):
        for i, c in enumerate(chunk):
            if c == '?':
                continue
            if pattern[i] == '?':
                pattern[i] = c
            elif pattern[i] != c:
                return False
    return True

def sizeOfSmallestPattern(barcode: str) -> int:
    result = max(1, len(set(barcode) - {'?'}))
    while not isPatternSizeValid(barcode, result):
        result += 1
    return result

barcodes = list(map(str.strip, stdin))
print(sum(map(sizeOfSmallestPattern, barcodes)))
print(sizeOfSmallestPattern(''.join(barcodes)))
